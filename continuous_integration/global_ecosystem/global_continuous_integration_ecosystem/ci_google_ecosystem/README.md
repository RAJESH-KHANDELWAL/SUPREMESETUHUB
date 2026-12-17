# Google Ecosystem — Global Continuous Integration Entry Points

This is the canonical repository-level Google CI entry point under the Global Continuous Integration Ecosystem.

The single execution authority is maintained at:
`backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_ecosystem/`

Run the Python suite:
```bash
python continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_ecosystem.py all
```

Run the PHP suite:
```bash
php continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_ecosystem.php all
```

Run a selected suite with Python:
```bash
python continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_ecosystem.py api
```

Both repository-level entry points delegate to the backend canonical runner. The category CI definitions remain organized in this Global Continuous Integration Ecosystem directory. Tests are offline by default and do not imply live Google service connectivity.
