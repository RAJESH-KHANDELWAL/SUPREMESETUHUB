<?php
declare(strict_types=1);

// Offline Google Integration entry points.
return [
    'scope' => 'integration',
    'source' => 'backend/integration/global_ecosystem/global_integration_ecosystem/google_integration_ecosystem/manager.php',
    'check' => 'backend/test/global_ecosystem/global_test_ecosystem/test_google_ecosystem/php/php_google_integration_ecosystem/test_google_integration_ecosystem.php',
    'workflow' => '.github/workflows/workflow_google_integration_ecosystem.yml',
];
