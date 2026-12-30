# Security

Report a vulnerability through [private reporting on GitHub](https://github.com/Mampiz/provenance-gate/security/advisories/new), not in a public issue. A way to get an image admitted without the expected provenance is the most serious one there is.

## What it depends on

- **Who can write a `BuildIdentity`.** It is the trust root. Whoever can write one can choose which workflow is trusted, so only the platform's ServiceAccount should be bound to `provenance-gate-registrar`.
- **The public Sigstore instance**, whose trusted root is fetched at start-up.
- **The reusable workflow `build-sign.yml`.** Whoever can change it on `main` can change what a trusted build is.

## Known limits

- **It fails open.** `failurePolicy` is `Ignore`: when the webhook is down or cannot be reached, images are admitted unverified. When it is up but a check runs out of time, the image is refused. [ADR 0009](docs/decisions/0009-failure-policy-starts-at-ignore.md) says why, and what has to be true before it changes.
- **Only namespaces that opt in are guarded.** Whoever can change the labels of a namespace can take it out. [ADR 0010](docs/decisions/0010-the-webhook-is-opt-in-per-namespace.md)
- **It proves where an image was built, not that it is safe.** A vulnerable dependency built by the right workflow is admitted.
