# Google Integration Ecosystem

Canonical Google integration domain under:

`backend/integration/global_ecosystem/global_integration_ecosystem/google_integration_ecosystem/`

Covers Google OAuth 2.0, Workspace APIs, Google Cloud APIs, service-account/workload identity
integration boundaries, capability metadata and secret-safe readiness.

The adapter is offline-first. Credentials must be supplied by the application through its
secret manager or workload identity. No credentials are committed and no live connectivity
is claimed by metadata checks.
