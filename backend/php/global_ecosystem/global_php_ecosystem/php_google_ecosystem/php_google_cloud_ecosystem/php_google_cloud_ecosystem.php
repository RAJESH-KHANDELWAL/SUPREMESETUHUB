<?php
declare(strict_types=1);

// Offline Google Cloud entry points.
return [
    'scope' => 'cloud',
    'source' => 'backend/cloud/global_ecosystem/global_cloud_ecosystem/google_cloud_ecosystem/manager.php',
    'check' => 'backend/test/global_ecosystem/global_test_ecosystem/test_google_ecosystem/php/php_google_cloud_ecosystem/test_google_cloud_ecosystem.php',
    'workflow' => '.github/workflows/workflow_google_cloud_ecosystem.yml',
];
