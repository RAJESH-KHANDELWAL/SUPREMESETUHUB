<?php
declare(strict_types=1);

// Offline Google Provider Governance Core entry points.
return [
    'scope' => 'provider_governance_core',
    'source' => 'backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem/google_provider_governance_core_ecosystem/README.md',
    'check' => 'backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_core_ecosystem/ci_google_provider_governance_core_ecosystem/ci_google_provider_governance_core_ecosystem.yml',
    'workflow' => '.github/workflows/workflow_google_provider_governance_core_ecosystem.yml',
];
