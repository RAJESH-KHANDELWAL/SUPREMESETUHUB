<?php
declare(strict_types=1);

require_once __DIR__ . '/../../../../continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_system_intelligence_ecosystem/ci_system_intelligence_ecosystem.php';

$result = system_intelligence_check();
if ($result['missing'] !== []) {
    fwrite(STDERR, "Missing required paths: " . implode(', ', $result['missing']) . PHP_EOL);
    exit(1);
}
if ($result['mismatches'] !== []) {
    fwrite(STDERR, "Mirror mismatches: " . implode(', ', $result['mismatches']) . PHP_EOL);
    exit(1);
}
echo "PASS: daily intelligence PHP contract and root/backend mirrors" . PHP_EOL;
