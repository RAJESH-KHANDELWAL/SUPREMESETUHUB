<?php
declare(strict_types=1);
/** Focused Global Foundation Ecosystem PHP contract and syntax checks. */
$root = dirname(__DIR__, 4);
$managerFile = $root . '/backend/foundation/global_ecosystem/global_foundation_ecosystem/manager.php';
$parentManagerFile = $root . '/backend/foundation/global_ecosystem/manager.php';
$testFile = $root . '/backend/test/test_backend_global_foundation_ecosystem.php';
foreach ([$managerFile, $parentManagerFile, $testFile] as $file) {
    if (!is_file($file)) {
        fwrite(STDERR, "Global Foundation PHP CI file missing: {$file}\n");
        exit(2);
    }
    $status = 0;
    passthru(escapeshellarg(PHP_BINARY) . ' -l ' . escapeshellarg($file), $status);
    if ($status !== 0) exit($status);
}
require_once $managerFile;
$manager = new BackendGlobalFoundationEcosystemManager();
$report = $manager->health();
if (($report['healthy'] ?? false) !== true
    || ($report['expected_domain_count'] ?? 0) !== 12
    || ($report['present_domain_count'] ?? 0) !== 12
    || ($report['provider_operations_enabled'] ?? true) !== false
    || ($report['implementation_status'] ?? '') !== 'STRUCTURE_SCAFFOLD_ONLY') {
    fwrite(STDERR, "Global Foundation Ecosystem PHP contract failed.\n");
    exit(1);
}
echo "GLOBAL FOUNDATION ECOSYSTEM PHP CI: PASS\n";
