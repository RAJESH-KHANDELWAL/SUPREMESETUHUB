<?php
declare(strict_types=1);
$root = dirname(__DIR__);
$reportPath = $root . '/ADOBE_CORE_PACKAGE_RECONCILIATION.json';
$report = json_decode((string)file_get_contents($reportPath), true, 512, JSON_THROW_ON_ERROR);
$entries = $report['unmapped_scaffolds'] ?? [];
if (count($entries) !== 71) { fwrite(STDERR, "Expected 71 Adobe product adapters.\n"); exit(1); }
foreach ($entries as $entry) {
    $directory = $entry['package_directory'] ?? '';
    $managerPath = $root . '/' . $directory . '/manager.php';
    if (!is_file($managerPath)) { fwrite(STDERR, "Missing PHP manager: {$directory}\n"); exit(1); }
    $manager = include $managerPath;
    if (!is_object($manager) || !method_exists($manager, 'getMetadata') || !method_exists($manager, 'getReadiness')) {
        fwrite(STDERR, "Invalid PHP manager contract: {$directory}\n"); exit(1);
    }
    $metadata = $manager->getMetadata();
    $readiness = $manager->getReadiness();
    if (($metadata['package_directory'] ?? null) !== $directory || ($metadata['matched_official_name'] ?? null) !== ($entry['matched_official_name'] ?? null)) {
        fwrite(STDERR, "Incorrect product metadata: {$directory}\n"); exit(1);
    }
    if (($metadata['implementation']['status'] ?? null) !== 'METADATA_ADAPTER_ONLY' || ($metadata['live_connection_verified'] ?? true) !== false || ($readiness['integration_ready'] ?? true) !== false) {
        fwrite(STDERR, "Unsafe readiness status: {$directory}\n"); exit(1);
    }
}
echo "Adobe unmapped product PHP managers: 71 passed.\n";
