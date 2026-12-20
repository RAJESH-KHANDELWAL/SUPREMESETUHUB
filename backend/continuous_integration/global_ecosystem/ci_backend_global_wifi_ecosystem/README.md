# CI Backend Global WiFi Ecosystem

Backend-level entry point for the global WiFi ecosystem CI package.

## Canonical runner

The backend WiFi CI implementation remains in:
`backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_wifi_ecosystem/`

This sibling package deliberately delegates to that canonical runner. It does not duplicate test definitions or create a second source of truth.

## Entry points

- `ci_backend_global_wifi_ecosystem.py` delegates to the canonical Python runner.
- `ci_backend_global_wifi_ecosystem.php` delegates to the canonical PHP runner.

Run either entry point from the repository root. Supported selections are `all`, `wifi`, `core`, `engine`, `config`, and `provider`.

This directory is a sibling of `global_continuous_integration_ecosystem/`, not a child of it.
