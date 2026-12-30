package provenance

import (
	"context"
	"errors"
	"net/http"
	"net/http/httptest"
	"strings"
	"testing"
	"time"

	"github.com/google/go-containerregistry/pkg/name"
)

// The admission handler answers within its own timeout only if every registry
// call gives up with the context. One that did not would push the decision past
// the deadline of the API server, which admits the workload.
func TestRegistryCallsStopAtTheDeadline(t *testing.T) {
	release := make(chan struct{})
	slow := httptest.NewServer(http.HandlerFunc(func(http.ResponseWriter, *http.Request) { <-release }))
	defer slow.Close()
	defer close(release)

	registry, err := NewRegistry()
	if err != nil {
		t.Fatal(err)
	}
	host := strings.TrimPrefix(slow.URL, "http://")
	digest, err := name.NewDigest(host + "/app@sha256:" + strings.Repeat("a", 64))
	if err != nil {
		t.Fatal(err)
	}

	calls := map[string]func(context.Context) error{
		"resolve": func(ctx context.Context) error {
			_, err := registry.Resolve(ctx, host+"/app:v1")
			return err
		},
		"fetch attestations": func(ctx context.Context) error {
			_, err := registry.FetchAttestations(ctx, digest, SLSAProvenancePredicateType)
			return err
		},
	}
	for what, call := range calls {
		t.Run(what, func(t *testing.T) {
			ctx, cancel := context.WithTimeout(context.Background(), 200*time.Millisecond)
			defer cancel()
			started := time.Now()
			err := call(ctx)
			if !errors.Is(err, context.DeadlineExceeded) {
				t.Fatalf("got %v, want the deadline to be what stopped it", err)
			}
			if took := time.Since(started); took > 2*time.Second {
				t.Fatalf("took %s after a deadline of 200ms", took)
			}
		})
	}
}
