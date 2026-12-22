# Adobe Ecosystem — Global Continuous Integration Entry Points

This is the repository-level Adobe CI entry point. The canonical execution authority is maintained at:

`backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_adobe_ecosystem/ci_adobe_ecosystem/`

Run the complete implemented Adobe suite:

```bash
python continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_adobe_ecosystem/ci_adobe_ecosystem.py all
php continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_adobe_ecosystem/ci_adobe_ecosystem.php all
```

Run the core suite only:

```bash
python continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_adobe_ecosystem/ci_adobe_ecosystem.py core
```

The root Python and PHP entry points delegate to the backend canonical runners. Category CI definitions remain organized in this directory. Checks are offline by default; passing them does not establish live Adobe API authentication, account entitlements, or service connectivity.
