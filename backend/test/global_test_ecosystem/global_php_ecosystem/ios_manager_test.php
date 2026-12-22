<?php
require_once __DIR__ . '/../../../infrastructure/global_ecosystem/global_infrastructure_ecosystem/ios/global_ecosystem/global_ios_ecosystem/manager.php';
$health = (new GlobalIOSEcosystemManager())->health();
if (!$health['healthy']) {
    fwrite(STDERR, "Global iOS ecosystem checks failed: " . json_encode($health['checks']) . PHP_EOL);
    exit(1);
}
if ($health['provider_operations_enabled'] !== false) {
    fwrite(STDERR, "Provider operations must remain disabled until implemented." . PHP_EOL);
    exit(1);
}
echo "GLOBAL IOS INFRASTRUCTURE ECOSYSTEM PHP TEST: PASS" . PHP_EOL;
