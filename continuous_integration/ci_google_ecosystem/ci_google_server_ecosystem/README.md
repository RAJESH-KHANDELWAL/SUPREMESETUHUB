# Google Server CI

Root and backend CI runners must remain byte-identical:

- `continuous_integration/ci_google_server_ecosystem/`
- `backend/continuous_integration/ci_google_server_ecosystem/`

Run from the repository root:

```bash
php continuous_integration/ci_google_server_ecosystem/ci_google_server_ecosystem.php
php backend/continuous_integration/ci_google_server_ecosystem/ci_google_server_ecosystem.php
```

The runner checks the provider-level manager, catalogue and structure tests, every discovered SERVER product namespace's `test_manager.py` and `test.py`, and root/backend CI mirror parity. The PHP entry point additionally lints all PHP files in both SERVER package roots.

These are offline repository-contract checks. They do not prove that Google offers a dedicated server for every indexed product, that a deployment exists, or that a live Google connection is configured.
