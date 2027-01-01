<?php
declare(strict_types=1);

// Offline Google Configuration entry points.
return [
    'scope' => 'configuration',
    'source' => 'backend/config/global_ecosystem/global_config_ecosystem/google_config_ecosystem/manager.php',
    'check' => 'backend/test/global_ecosystem/global_test_ecosystem/test_google_ecosystem/php/php_google_config_ecosystem/test_google_config_ecosystem.php',
    'workflow' => '.github/workflows/workflow_google_configuration_ecosystem.yml',
];
