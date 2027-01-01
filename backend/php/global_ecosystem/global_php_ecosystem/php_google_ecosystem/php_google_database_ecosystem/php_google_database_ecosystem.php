<?php
declare(strict_types=1);

// Offline Google Database entry points.
return [
    'scope' => 'database',
    'source' => 'backend/database/global_ecosystem/global_database_ecosystem/google_database_ecosystem/manager.php',
    'check' => 'backend/test/global_ecosystem/global_test_ecosystem/test_google_ecosystem/php/php_google_database_ecosystem/test_google_database_ecosystem.php',
    'workflow' => '.github/workflows/workflow_google_database_ecosystem.yml',
];
