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

## Inventory and evidence boundary

The current repository inventory contains **147 ENGINE product packages**:

- **129 canonical packages** aligned with the Google CORE product index.
- **18 supplemental ENGINE namespaces**, separately classified and retained.
- All 147 package folders are expected to be represented in the ENGINE mapping matrix and product index.

These are repository inventory counts, not Google's official product/API counts. The supplemental namespaces are repository-defined extensions, not a claim that Google publishes an equivalent taxonomy.

The reconciled inventory records **135 packages with official technical evidence**, **9 `NO_PUBLIC_API_DOCUMENTED`**, **3 `PRODUCT_RETIRED_OR_MERGED`**, **0 pending dispositions**, and **0 verified live integrations**. The 9 no-API rows are scoped to the absence of a documented public product-specific API; related platform APIs and partner-only interfaces are not silently treated as product APIs. The 3 retired/merged rows are not active standalone products. Documentation evidence does not prove live Google connectivity, OAuth authorization, or remote workload execution.

Do not promote a mapping or live-integration status without product-specific official technical evidence and a separately approved, evidenced live test. Never place credentials or tokens in source files, catalogues, or test output.

A non-zero exit code indicates a failed validation step.


Final inventory disposition (snapshot 2026-12-08): 135 with official technical evidence; 9 `NO_PUBLIC_API_DOCUMENTED`; 3 `PRODUCT_RETIRED_OR_MERGED`; 0 pending; 0 verified live integrations. Each no-API/retired row has a product-specific reason and official source evidence in the matrix and package scope. These categories are not counted as implemented integrations.

 
## Google Provider ENGINE official-data contract

The regression suite includes `google_provider_engine_ecosystem/test_provider_engine.py` and the PHP contract `test_provider_engine.php`. The package's source register is restricted to Google-owned official documentation; repository and CI metadata remain outside provider data.
