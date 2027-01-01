<?php
declare(strict_types=1);

// Offline Google API entry points.
return [
    'scope' => 'api',
    'source' => 'backend/api/global_ecosystem/global_api_ecosystem/google_api_ecosystem/manager.php',
    'check' => 'backend/test/global_ecosystem/global_test_ecosystem/test_google_ecosystem/php/php_google_api_ecosystem/test_google_api_ecosystem.php',
    'workflow' => '.github/workflows/workflow_google_api_ecosystem.yml',
];
