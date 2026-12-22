# Google Ecosystem CI — Canonical Runner

This directory contains the single backend execution authority for Google Ecosystem regression tests. The repository-root Python/PHP entry points delegate here; root and backend CI folder copies must remain byte-for-byte identical for mirrored files.

## Supported suites
Core, API, Engine, Provider, Storage, Server, Cloud, Database, Config, Integration, DNS, Monitoring and Model.

## Run
    python backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_ecosystem/ci_google_ecosystem.py new
    php backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_ecosystem/ci_google_ecosystem.php new
    python backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_ecosystem/ci_google_ecosystem.py all
    python backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_ecosystem/ci_google_ecosystem.py config
    python backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_ecosystem/ci_google_ecosystem.py integration
    python backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_ecosystem/ci_google_ecosystem.py dns
    python backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_ecosystem/ci_google_ecosystem.py monitoring
    python backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_ecosystem/ci_google_ecosystem.py model
    php backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_ecosystem/ci_google_ecosystem.php all

The new command executes the baseline Google suite plus Config, Integration, DNS, Monitoring and Model suites, which are orchestrated by the master workflow. The all command executes suites whose test files exist on the current Git ref and reports absent suites as skipped. Explicit suite selection is strict and exits non-zero if its required test file is missing. Tests are offline by default; no result claims live Google API connectivity.
