# Changelog

All notable changes to this project are documented here.
The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-12-07

First release.

### Added
- A reusable `build-sign` workflow that builds the image and publishes SLSA
  provenance, a keyless cosign signature and an SBOM attestation.
- The `BuildIdentity` API, the provenance verifier and a validating admission
  webhook that refuses images built by the wrong workflow.
- Binding of a `WebApp` to the workflow that built its service.
- A Kyverno baseline policy corpus with Chainsaw tests.
- A local kind environment with cert-manager, and one verifier script per phase.
- `install.yaml` attached to the release.
- Documentation: getting started, architecture, troubleshooting, benchmarks,
  design decisions and contributing.

[0.1.0]: https://github.com/Mampiz/provenance-gate/releases/tag/v0.1.0
