<?php
declare(strict_types=1);

// Offline Google Server entry points.
return [
    'scope' => 'server',
    'source' => 'backend/server/global_ecosystem/global_server_ecosystem/google_server_ecosystem/manager.php',
    'check' => 'backend/test/global_ecosystem/global_test_ecosystem/test_google_ecosystem/php/php_google_server_ecosystem/test_google_server_ecosystem.php',
    'workflow' => '.github/workflows/workflow_google_server_ecosystem.yml',
];
