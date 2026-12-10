# GOOGLE ENGINE CI

The Google ENGINE CI runners are mirrored in two locations:

- `ci_google_engine_ecosystem/`
- `backend/ci_google_engine_ecosystem/`

Both copies must remain byte-identical.

## Run the complete validation

From the repository root:

```bash
php ci_google_engine_ecosystem/ci_google_engine_ecosystem.php
php backend/ci_google_engine_ecosystem/ci_google_engine_ecosystem.php
```

Each PHP entry point runs the Python regression suite and recursively checks PHP syntax under:

`backend/engine/global_ecosystem/global_engine_ecosystem/`

## Python-only validation

```bash
python ci_google_engine_ecosystem/ci_google_engine_ecosystem.py
python backend/ci_google_engine_ecosystem/ci_google_engine_ecosystem.py
```

The Python runner:

1. Verifies the root and backend copies of the Python runner, PHP runner, and this README are byte-identical.
2. Confirms the two ENGINE regression test files exist.
3. Runs `backend/test/test_global_engine_ecosystem.py` and `backend/test/test_global_engine_provider_hierarchy.py`.
4. Compiles every Python module under the GLOBAL ENGINE source tree.

The GitHub Actions workflow also runs both PHP entry points independently and compares the mirrored CI files.

## Validation boundary

These checks validate the repository's offline ENGINE catalog, provider hierarchy, package structure, Python compilation, and PHP syntax. They do not prove live Google API connectivity, OAuth authorization, or remote workload execution. Live integration requires configured credentials, permissions, and a separately approved integration test.

A non-zero exit code indicates a failed validation step.
