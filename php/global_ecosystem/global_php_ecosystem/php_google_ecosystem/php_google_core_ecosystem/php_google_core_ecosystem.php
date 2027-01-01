<?php
declare(strict_types=1);

// Offline Google Core entry points.
return [
    'scope' => 'core',
    'source' => 'backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem/manager.php',
    'check' => 'backend/test/global_ecosystem/global_test_ecosystem/test_google_ecosystem/php/php_google_core_ecosystem/test_google_core_ecosystem.php',
    'workflow' => '.github/workflows/workflow_google_core_ecosystem.yml',
];
