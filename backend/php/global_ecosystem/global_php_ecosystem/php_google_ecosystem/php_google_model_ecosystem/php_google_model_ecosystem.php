<?php
declare(strict_types=1);

// Offline Google Model entry points.
return [
    'scope' => 'model',
    'source' => 'backend/model/global_ecosystem/global_model_ecosystem/google_model_ecosystem/manager.php',
    'check' => 'backend/test/global_ecosystem/global_test_ecosystem/test_google_ecosystem/php/php_google_model_ecosystem/test_google_model_ecosystem.php',
    'workflow' => '.github/workflows/workflow_google_model_ecosystem.yml',
];
