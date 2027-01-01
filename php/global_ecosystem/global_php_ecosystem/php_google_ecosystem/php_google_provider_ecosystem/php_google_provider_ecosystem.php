<?php
declare(strict_types=1);

// Offline Google Provider entry points.
return [
    'scope' => 'provider',
    'source' => 'backend/global_ecosystem/google_ecosystem/manager.php',
    'check' => 'backend/test/global_ecosystem/global_test_ecosystem/test_google_ecosystem/php/php_google_provider_ecosystem/test_google_provider_ecosystem.php',
    'workflow' => '.github/workflows/workflow_google_provider_ecosystem.yml',
];
