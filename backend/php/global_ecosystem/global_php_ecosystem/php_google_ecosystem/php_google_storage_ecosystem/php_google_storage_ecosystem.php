<?php
declare(strict_types=1);

// Offline Google Storage entry points.
return [
    'scope' => 'storage',
    'source' => 'backend/storage/global_ecosystem/global_storage_ecosystem/google_storage_ecosystem/manager.php',
    'check' => 'backend/test/global_ecosystem/global_test_ecosystem/test_google_ecosystem/php/php_google_storage_ecosystem/test_google_storage_ecosystem.php',
    'workflow' => '.github/workflows/workflow_google_storage_ecosystem.yml',
];
