# CI BACKEND WIFI ECOSYSTEM

Dedicated backend CI entry point for the canonical WiFi ecosystem.

## Structure
- `ci_backend_wifi_ecosystem.py` and `.php`: backend entry points that delegate to the canonical WiFi CI runners.
- `workflow/`: workflow definition.
- `test/py/` and `test/php/`: structural contract checks.

## Run
- Python: `python ci_backend_wifi_ecosystem.py all`
- PHP: `php ci_backend_wifi_ecosystem.php all`

The canonical implementation remains in `backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_wifi_ecosystem/`.
