# GOOGLE ENGINE CI

The standalone Google ENGINE CI entry points are mirrored in two locations:

- `ci_google_engine_ecosystem/`
- `backend/ci_google_engine_ecosystem/`

## Run the complete validation

From the repository root:

```bash
php ci_google_engine_ecosystem/ci_google_engine_ecosystem.php
php backend/ci_google_engine_ecosystem/ci_google_engine_ecosystem.php
```

Each PHP entry point runs the Python regression suite and recursively lints PHP files under:

`backend/engine/global_ecosystem/global_engine_ecosystem/google_engine_ecosystem/`

## Python-only validation

```bash
python ci_google_engine_ecosystem/ci_google_engine_ecosystem.py
python backend/ci_google_engine_ecosystem/ci_google_engine_ecosystem.py
```

The Python runner:

1. Verifies the root and backend copies of the Python runner, PHP runner, and this README are byte-identical.
2. Checks all required root regression tests.
3. Discovers every direct `google_*_engine_ecosystem` product package and verifies its required package tests.
4. Runs the root and all product-package contract/smoke tests.
5. Compiles every Python module under the Google ENGINE root.

The GitHub Actions workflow runs both PHP entry points independently and repeats the mirror comparison.

## Evidence and execution boundary

The current inventory contains 64 repository product namespaces. This is a repository count, not Google's official product/API count. A product folder or passing offline test does not prove a Google internal engine, official technical mapping, live API connection, OAuth authorization, or remote workload execution.

Product mappings remain pending until product-specific official technical evidence and capability scope are recorded. Live integration status must only change after a separately approved and evidenced live test. Never place credentials or tokens in source files, catalogues, or test output.

A non-zero exit code indicates a failed validation step.
