<?php
declare(strict_types=1);

$repoRoot = dirname(__DIR__, 7);
require_once $repoRoot . '/backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem/manager.php';

function expect(bool $condition, string $message): void {
    if (!$condition) { throw new RuntimeException($message); }
}

$hierarchy = GoogleCoreManager::providerHierarchy();
expect(($hierarchy['provider'] ?? null) === 'Google', 'Core provider must be Google.');
expect(($hierarchy['core_ecosystem'] ?? null) === 'GOOGLE CORE ECOSYSTEM', 'Core ecosystem identity mismatch.');
$payload = [
    'success' => true,
    'ecosystem_id' => 'GOOGLE-CORE-ECOSYSTEM',
    'status' => 'CATALOG_READY',
    'live_connection_verified' => false,
    'metadata' => ['api_key' => 'must-not-leak', 'catalog_count' => 23],
];
$normalized = GoogleCoreManager::normalizeResult($payload);
expect(!isset($normalized['metadata']['api_key']), 'Sensitive metadata must be removed recursively.');
expect(GoogleCoreManager::isLiveConnectionVerified($normalized) === false, 'Metadata must not claim live connectivity.');
$json = GoogleCoreManager::normalizeJson(json_encode($payload, JSON_THROW_ON_ERROR));
expect(is_string($json) && $json !== '', 'Core JSON normalization must return JSON.');
echo "GOOGLE CORE PHP TESTS: PASS\\n";
