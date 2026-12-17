# Google Integration Ecosystem CI

This folder provides the Python and PHP entry points for the Google integration ecosystem. Both entry points delegate to the canonical backend Google Ecosystem CI orchestrator, so the test mapping and execution logic remain centralized.

Root entry:
    python continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_integration_ecosystem/ci_google_integration_ecosystem.py
    php continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_integration_ecosystem/ci_google_integration_ecosystem.php

Backend entry:
    python backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_integration_ecosystem/ci_google_integration_ecosystem.py
    php backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_integration_ecosystem/ci_google_integration_ecosystem.php

The focused suite is selected by the central runner. Tests are offline by default and do not imply live Google service connectivity.
