<?php
declare(strict_types=1);

// Offline Google Master Governance Core entry points.
return [
    'scope' => 'master_governance_core',
    'source' => 'backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem/google_master_governance_core_ecosystem/README.md',
    'check' => 'backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_core_ecosystem/ci_google_master_governance_core_ecosystem/ci_google_master_governance_core_ecosystem.yml',
    'workflow' => '.github/workflows/workflow_google_master_governance_core_ecosystem.yml',
];
