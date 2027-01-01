<?php
declare(strict_types=1);

// Offline Google DNS entry points.
return [
    'scope' => 'dns',
    'source' => 'backend/dns/global_ecosystem/global_dns_ecosystem/google_dns/manager.php',
    'check' => 'backend/test/global_ecosystem/global_test_ecosystem/test_google_ecosystem/php/php_google_dns_ecosystem/test_google_dns_ecosystem.php',
    'workflow' => '.github/workflows/workflow_google_dns_ecosystem.yml',
];
