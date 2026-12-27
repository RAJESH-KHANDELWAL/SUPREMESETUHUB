# BACKEND GLOBAL ENGINE ECOSYSTEM CI

Backend-owned offline validation entry points within the global CI ecosystem.

Run from the repository root:

```bash
python backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_global_engine_ecosystem/ci_global_engine_ecosystem.py
php backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_global_engine_ecosystem/ci_global_engine_ecosystem.php
```

The Python runner validates the ENGINE provider hierarchy and master ecosystem
catalogue, verifies the required backend test files, and compiles the ENGINE
Python package tree. The PHP entry point runs the Python suite and lints PHP
files under `backend/engine/global_ecosystem/global_engine_ecosystem`.

This is offline structural/code validation. It does not authenticate with
providers or claim live external API connectivity.
