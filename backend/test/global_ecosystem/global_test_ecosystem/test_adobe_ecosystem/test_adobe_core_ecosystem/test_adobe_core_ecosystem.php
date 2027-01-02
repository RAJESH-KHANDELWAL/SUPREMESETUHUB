<?php
declare(strict_types=1);

/** Executable contract tests for the Adobe Core PHP interoperability facade. */
$root = dirname(__DIR__, 6) . '/backend/core/global_ecosystem/global_core_ecosystem/adobe_core_ecosystem';
require_once $root . '/manager.php';

function check(bool $condition, string $message): void {
    if (!$condition) {
        throw new RuntimeException('ADOBE_CORE_TEST_FAILED: ' . $message);
    }
}

$payload = [
    'success' => true,
    'ecosystem_id' => 'ADOBE-CORE-ECOSYSTEM',
    'status' => 'ready',
    'live_connection_verified' => false,
    'metadata' => ['provider' => 'Adobe', 'api_key' => 'must-not-leak'],
];

$normalized = AdobeCoreManager::normalizeResult($payload);
check($normalized['ecosystem_id'] === 'ADOBE-CORE-ECOSYSTEM', 'ecosystem ID is preserved');
check(!array_key_exists('api_key', $normalized['metadata']), 'nested secret fields are removed');
check(AdobeCoreManager::isLiveConnectionVerified($normalized) === false, 'unverified connection remains false');

$json = AdobeCoreManager::normalizeJson(json_encode($payload, JSON_THROW_ON_ERROR));
$decoded = json_decode($json, true, 512, JSON_THROW_ON_ERROR);
check($decoded['success'] === true, 'JSON round-trip preserves success');
check(!array_key_exists('api_key', $decoded['metadata']), 'JSON round-trip does not expose secrets');

$missingFieldRejected = false;
try {
    AdobeCoreManager::normalizeResult(['success' => true, 'status' => 'ready']);
} catch (InvalidArgumentException $exception) {
    $missingFieldRejected = str_contains($exception->getMessage(), 'ADOBE_CORE_FIELD_REQUIRED');
}
check($missingFieldRejected, 'missing required contract fields are rejected');

$typeRejected = false;
try {
    AdobeCoreManager::normalizeResult([
        'success' => 'yes',
        'ecosystem_id' => 'ADOBE-CORE-ECOSYSTEM',
        'status' => 'ready',
    ]);
} catch (InvalidArgumentException $exception) {
    $typeRejected = str_contains($exception->getMessage(), 'ADOBE_CORE_CONTRACT_TYPE_INVALID');
}
check($typeRejected, 'invalid contract field types are rejected');

echo "Adobe Core Ecosystem PHP tests passed.\n";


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
