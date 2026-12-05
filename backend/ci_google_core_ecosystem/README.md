# Google Core Continuous Integration

This directory contains the repository-level Google Core CI entry points.

## Combined run (recommended)

Run both Python regression tests and PHP syntax checks:

```bash
php backend/ci_google_core_ecosystem/google_core_ecosystem_ci.php
```

The combined PHP runner:
1. Executes the six-group Python Google Core regression suite.
2. Recursively checks PHP syntax with `php -l` in:
   - `backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem/`
   - `backend/global_ecosystem/google_ecosystem/`
3. Returns a non-zero exit code if the Python suite or any PHP syntax check fails.

Set `PYTHON` if the Python executable is not named `python3` (or `python` on Windows).

## Python-only run

```bash
python backend/ci_google_core_ecosystem/google_core_ecosystem_ci.py
```

Or use the mirrored backend entry point:

```bash
python backend/ci_google_core_ecosystem/google_core_ecosystem_ci.py
```

If dependencies are not installed:

```bash
python -m pip install -r backend/requirements.txt
```

## PHP-only syntax check

The combined runner performs PHP syntax checks after Python passes. PHP syntax validation is not the same as PHP unit or integration testing; it does not prove runtime behavior.

## Scope and automation

These runners are portable test entry points. They do not call Google APIs, perform OAuth, access user accounts, or deploy services.

GitHub Actions automatically discovers workflow definitions only under `.github/workflows/`. Copies under `.github/workflow/` or `workflow/` are reference files and are not independently auto-triggered. Do not delete the discoverable directory until an alternative CI provider or runner has been configured and verified.
