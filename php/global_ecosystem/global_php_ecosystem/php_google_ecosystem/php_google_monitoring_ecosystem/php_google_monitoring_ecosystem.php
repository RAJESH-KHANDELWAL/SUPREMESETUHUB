<?php
declare(strict_types=1);

// Offline Google Monitoring entry points.
return [
    'scope' => 'monitoring',
    'source' => 'backend/monitoring/global_ecosystem/global_monitoring_ecosystem/google_monitoring_ecosystem/manager.php',
    'check' => 'backend/test/global_ecosystem/global_test_ecosystem/test_google_ecosystem/php/php_google_monitoring_ecosystem/test_google_monitoring_ecosystem.php',
    'workflow' => '.github/workflows/workflow_google_monitoring_ecosystem.yml',
];
