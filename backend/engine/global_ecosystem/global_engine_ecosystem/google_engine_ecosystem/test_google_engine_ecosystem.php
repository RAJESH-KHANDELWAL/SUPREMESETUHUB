<?php
declare(strict_types=1);

/** Offline integration smoke test for the GOOGLE ENGINE ECOSYSTEM PHP facade. */
require_once __DIR__ . '/manager.php';

function assertGoogleEngineTest(bool $condition, string $message): void
{
    if (!$condition) {
        fwrite(STDERR, "GOOGLE ENGINE PHP TEST FAIL: {$message}\n");
        exit(1);
    }
}

$status = GoogleEngineEcosystemManager::status();
assertGoogleEngineTest(($status['layer'] ?? null) === 'ENGINE', 'layer must be ENGINE');
assertGoogleEngineTest(($status['ecosystem'] ?? null) === 'GOOGLE ENGINE ECOSYSTEM', 'ecosystem identity mismatch');
assertGoogleEngineTest(($status['live_connection_verified'] ?? null) === false, 'offline boundary must remain explicit');
assertGoogleEngineTest(($status['product_index_count'] ?? null) === 147, 'product index count must match the validated inventory');
assertGoogleEngineTest(($status['canonical_core_product_count'] ?? null) === 129, 'canonical package count mismatch');
assertGoogleEngineTest(($status['supplemental_engine_namespace_count'] ?? null) === 18, 'supplemental package count mismatch');
assertGoogleEngineTest(($status['technical_mapping_counts_reconcile'] ?? false) === true, 'technical mapping counts must reconcile');
assertGoogleEngineTest(array_sum($status['technical_mapping_status_counts'] ?? []) === 147, 'mapping status counts must total the product inventory');
assertGoogleEngineTest(($status['live_connection_verified_count'] ?? -1) === 0, 'no live integration is verified');

$inventory = GoogleEngineEcosystemManager::listChildEcosystems();
assertGoogleEngineTest(($inventory['count'] ?? -1) === count($inventory['children'] ?? []), 'inventory count mismatch');
assertGoogleEngineTest(($inventory['provider'] ?? null) === 'Google', 'provider identity mismatch');

$invalidIndex = json_decode((string) file_get_contents(__DIR__ . '/product_ecosystem_index.json'), true, 512, JSON_THROW_ON_ERROR);
$invalidIndex['product_ecosystems'][0]['technical_mapping_status'] = 'UNKNOWN_STATUS';
try {
    GoogleEngineEcosystemManager::validateProductIndex($invalidIndex);
    assertGoogleEngineTest(false, 'unknown mapping status in index must be rejected');
} catch (UnexpectedValueException $exception) {
    assertGoogleEngineTest(str_starts_with($exception->getMessage(), 'INVALID_ENGINE_TECHNICAL_MAPPING_STATUS:'), 'unknown mapping status error contract mismatch');
}
$invalidIndex = json_decode((string) file_get_contents(__DIR__ . '/product_ecosystem_index.json'), true, 512, JSON_THROW_ON_ERROR);
$invalidIndex['product_ecosystems'][0]['live_connection_verified'] = 'false';
try {
    GoogleEngineEcosystemManager::validateProductIndex($invalidIndex);
    assertGoogleEngineTest(false, 'non-boolean live flag in index must be rejected');
} catch (UnexpectedValueException $exception) {
    assertGoogleEngineTest(str_starts_with($exception->getMessage(), 'ENGINE_LIVE_CONNECTION_FLAG_MUST_BE_BOOLEAN:'), 'invalid live flag error contract mismatch');
}
$invalidIndex = json_decode((string) file_get_contents(__DIR__ . '/product_ecosystem_index.json'), true, 512, JSON_THROW_ON_ERROR);
$invalidIndex['layer_package_count']++;
try {
    GoogleEngineEcosystemManager::validateProductIndex($invalidIndex);
    assertGoogleEngineTest(false, 'index row count mismatch must be rejected');
} catch (UnexpectedValueException $exception) {
    assertGoogleEngineTest($exception->getMessage() === 'ENGINE_PRODUCT_INDEX_COUNT_MISMATCH', 'index count mismatch error contract mismatch');
}

$products = GoogleEngineEcosystemManager::listProducts();
assertGoogleEngineTest(count($products) === 147, 'PHP product listing must return all indexed products');
$pending = GoogleEngineEcosystemManager::listProducts('NOT_YET_VERIFIED');
assertGoogleEngineTest(count($pending) === ($status['technical_mapping_pending_count'] ?? -1), 'status-filtered product listing mismatch');
try {
    GoogleEngineEcosystemManager::listProducts('INVALID_STATUS');
    assertGoogleEngineTest(false, 'invalid product status must be rejected');
} catch (InvalidArgumentException $exception) {
    assertGoogleEngineTest($exception->getMessage() === 'INVALID_ENGINE_TECHNICAL_MAPPING_STATUS', 'invalid status error contract mismatch');
}

$normalized = GoogleEngineEcosystemManager::normalizeOperation([
    'operation_id' => '  offline-smoke  ',
    'operation_type' => '  INSPECT  ',
]);
assertGoogleEngineTest($normalized['operation_id'] === 'offline-smoke', 'operation ID normalization failed');
assertGoogleEngineTest($normalized['operation_type'] === 'INSPECT', 'operation type normalization failed');
assertGoogleEngineTest($normalized['execution_enabled'] === false, 'execution must remain disabled');

echo "GOOGLE ENGINE PHP TEST: PASS\n";
