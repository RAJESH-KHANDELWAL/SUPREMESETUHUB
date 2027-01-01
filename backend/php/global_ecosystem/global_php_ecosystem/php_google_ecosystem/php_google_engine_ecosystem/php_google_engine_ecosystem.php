<?php
declare(strict_types=1);

// Offline Google Engine entry points.
return [
    'scope' => 'engine',
    'source' => 'backend/engine/global_ecosystem/global_engine_ecosystem/google_engine_ecosystem/manager.php',
    'check' => 'backend/test/global_ecosystem/global_test_ecosystem/test_google_ecosystem/php/php_google_engine_ecosystem/test_google_engine_ecosystem.php',
    'workflow' => '.github/workflows/workflow_google_engine_ecosystem.yml',
];
