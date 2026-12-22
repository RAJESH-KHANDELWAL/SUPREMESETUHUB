# Backend Global WiFi Ecosystem CI

Dedicated CI package for the **Backend Global WiFi Ecosystem**.

## Structure

- `workflow/workflow_backend_global_wifi_ecosystem.yml` — workflow definition.
- `test/py/test_backend_global_wifi_ecosystem.py` — Python contract checks.
- `test/php/test_backend_global_wifi_ecosystem.php` — PHP contract checks.
- `ci_backend_global_wifi_ecosystem.py` — Python CI entry point.
- `ci_backend_global_wifi_ecosystem.php` — PHP CI entry point.

The entry points execute the existing WiFi contract suites through the canonical backend WiFi CI runner. The dedicated tests verify that the Backend Global WiFi CI entry points and canonical runners are present; they do not replace the underlying WiFi test suites.

Run from repository root:

```bash
python backend/continuous_integration/global_ecosystem/ci_backend_global_wifi_ecosystem/ci_backend_global_wifi_ecosystem.py all
php backend/continuous_integration/global_ecosystem/ci_backend_global_wifi_ecosystem/ci_backend_global_wifi_ecosystem.php all
python backend/continuous_integration/global_ecosystem/ci_backend_global_wifi_ecosystem/test/py/test_backend_global_wifi_ecosystem.py
php backend/continuous_integration/global_ecosystem/ci_backend_global_wifi_ecosystem/test/php/test_backend_global_wifi_ecosystem.php
```
