# GLOBAL ENGINE ECOSYSTEM CI

Standalone offline validation entry points, mirrored at the repository root and
under `backend/`.

Run from the repository root:

```bash
python ci_global_engine_ecosystem/ci_global_engine_ecosystem.py
php ci_global_engine_ecosystem/ci_global_engine_ecosystem.php
php backend/ci_global_engine_ecosystem/ci_global_engine_ecosystem.php
```

The Python runner validates the ENGINE provider hierarchy and master ecosystem
catalogue, checks the root/backend CI mirrors, and compiles the ENGINE Python
package tree. The PHP entry point runs the Python suite and lints PHP files
under `backend/engine/global_ecosystem/global_engine_ecosystem`.

This is offline structural/code validation. It does not authenticate with
providers or claim live external API connectivity.
