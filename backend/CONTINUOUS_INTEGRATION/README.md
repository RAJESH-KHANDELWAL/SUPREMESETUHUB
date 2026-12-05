# Google Core Continuous Integration

This directory contains the repository-level Google Core CI entry point.

## Run

From the repository root:

```bash
python CONTINUOUS_INTEGRATION/google_core_ecosystem_ci.py
```

Or use the mirrored backend entry point:

```bash
python backend/CONTINUOUS_INTEGRATION/google_core_ecosystem_ci.py
```

If dependencies are not installed, install them first:

```bash
python -m pip install -r backend/requirements.txt
```

Then run either entry point. Both Python entry-point files are intended to remain byte-for-byte identical.

## Scope

The runner executes six offline test groups covering Google Core domains, Core/API product parity, official-product scaffolding, the shared 109-package contract, and the official inventory/source synchronizer.

This runner does not call Google APIs, perform OAuth, access user accounts, deploy services, or claim live integrations. A successful run means only that the listed repository tests passed in that environment.

## Automation

This script is a portable CI test runner. It can be invoked by GitHub Actions, another CI provider, or a local developer. GitHub Actions automatically discovers workflow definitions only under .github/workflows/; copies under other directories are not independently auto-triggered.
