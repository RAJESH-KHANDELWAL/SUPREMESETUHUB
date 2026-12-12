# Google PROVIDER Ecosystem Workflow

This package contains the Google PROVIDER ecosystem workflow mirror.

- Canonical executable entrypoint: `.github/workflows/workflow_google_provider_ecosystem.yml`.
- Package YAML is synchronized across the six root/backend workflow locations.
- GitHub Actions discovers the canonical flat entrypoint; nested package YAML is an organized mirror validated by the master workflow.
- CI runners remain in the corresponding root and backend `continuous_integration/ci_google_ecosystem/ci_google_provider_ecosystem/` directories.
