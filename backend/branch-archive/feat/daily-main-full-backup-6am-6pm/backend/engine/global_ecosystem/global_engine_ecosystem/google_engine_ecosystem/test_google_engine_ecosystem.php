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

$invalidIndex = json_decode((string) file_get_contents(__DIR__ . '/product_ecosystem_index.json'), true, 512, JSON_THROW_ON_ERROR);
unset($invalidIndex['product_ecosystems'][0]['product_name']);
try {
    GoogleEngineEcosystemManager::validateProductIndex($invalidIndex);
    assertGoogleEngineTest(false, 'missing required product field must be rejected');
} catch (UnexpectedValueException $exception) {
    assertGoogleEngineTest(str_starts_with($exception->getMessage(), 'ENGINE_PRODUCT_ROW_MISSING_FIELD:'), 'missing product field error contract mismatch');
}
$invalidIndex = json_decode((string) file_get_contents(__DIR__ . '/product_ecosystem_index.json'), true, 512, JSON_THROW_ON_ERROR);
$invalidIndex['canonical_core_product_count']++;
try {
    GoogleEngineEcosystemManager::validateProductIndex($invalidIndex);
    assertGoogleEngineTest(false, 'canonical inventory count mismatch must be rejected');
} catch (UnexpectedValueException $exception) {
    assertGoogleEngineTest($exception->getMessage() === 'ENGINE_CANONICAL_CORE_PRODUCT_COUNT_MISMATCH', 'canonical count error contract mismatch');
}
$invalidIndex = json_decode((string) file_get_contents(__DIR__ . '/product_ecosystem_index.json'), true, 512, JSON_THROW_ON_ERROR);
$supplementalIndex = null;
foreach ($invalidIndex['product_ecosystems'] as $position => $row) {
    if (($row['inventory_class'] ?? null) === 'SUPPLEMENTAL_ENGINE_NAMESPACE') {
        $supplementalIndex = $position;
        break;
    }
}
assertGoogleEngineTest($supplementalIndex !== null, 'fixture must contain a supplemental ENGINE namespace');
unset($invalidIndex['product_ecosystems'][$supplementalIndex]['inventory_class']);
try {
    GoogleEngineEcosystemManager::validateProductIndex($invalidIndex);
    assertGoogleEngineTest(false, 'unclassified supplemental namespace must be rejected');
} catch (UnexpectedValueException $exception) {
    assertGoogleEngineTest(str_starts_with($exception->getMessage(), 'ENGINE_SUPPLEMENTAL_PRODUCT_MISSING_CLASSIFICATION:'), 'supplemental classification error contract mismatch');
}
$invalidIndex = json_decode((string) file_get_contents(__DIR__ . '/product_ecosystem_index.json'), true, 512, JSON_THROW_ON_ERROR);
$invalidIndex['supplemental_engine_namespace_count']++;
try {
    GoogleEngineEcosystemManager::validateProductIndex($invalidIndex);
    assertGoogleEngineTest(false, 'supplemental inventory count mismatch must be rejected');
} catch (UnexpectedValueException $exception) {
    assertGoogleEngineTest($exception->getMessage() === 'ENGINE_SUPPLEMENTAL_NAMESPACE_COUNT_MISMATCH', 'supplemental count error contract mismatch');
}

$invalidIndex = json_decode((string) file_get_contents(__DIR__ . '/product_ecosystem_index.json'), true, 512, JSON_THROW_ON_ERROR);
$invalidIndex['product_ecosystems'][1]['product_id'] = $invalidIndex['product_ecosystems'][0]['product_id'];
try {
    GoogleEngineEcosystemManager::validateProductIndex($invalidIndex);
    assertGoogleEngineTest(false, 'duplicate product IDs must be rejected');
} catch (UnexpectedValueException $exception) {
    assertGoogleEngineTest(str_starts_with($exception->getMessage(), 'DUPLICATE_ENGINE_PRODUCT_ID:'), 'duplicate product ID error contract mismatch');
}
$invalidIndex = json_decode((string) file_get_contents(__DIR__ . '/product_ecosystem_index.json'), true, 512, JSON_THROW_ON_ERROR);
$invalidIndex['product_ecosystems'][1]['folder'] = $invalidIndex['product_ecosystems'][0]['folder'];
$invalidIndex['product_ecosystems'][1]['path'] = $invalidIndex['product_ecosystems'][0]['path'];
try {
    GoogleEngineEcosystemManager::validateProductIndex($invalidIndex);
    assertGoogleEngineTest(false, 'duplicate product folders must be rejected');
} catch (UnexpectedValueException $exception) {
    assertGoogleEngineTest(str_starts_with($exception->getMessage(), 'DUPLICATE_ENGINE_PRODUCT_FOLDER:'), 'duplicate product folder error contract mismatch');
}
$invalidIndex = json_decode((string) file_get_contents(__DIR__ . '/product_ecosystem_index.json'), true, 512, JSON_THROW_ON_ERROR);
$invalidIndex['product_ecosystems'][0]['path'] .= '/unexpected';
try {
    GoogleEngineEcosystemManager::validateProductIndex($invalidIndex);
    assertGoogleEngineTest(false, 'product path/folder mismatch must be rejected');
} catch (UnexpectedValueException $exception) {
    assertGoogleEngineTest(str_starts_with($exception->getMessage(), 'ENGINE_PRODUCT_PATH_FOLDER_MISMATCH:'), 'product path mismatch error contract mismatch');
}

$products = GoogleEngineEcosystemManager::listProducts();
assertGoogleEngineTest(count($products) === 147, 'PHP product listing must return all indexed products');
$mappingStatuses = [
    'NOT_YET_VERIFIED',
    'OFFICIAL_TECHNICAL_EVIDENCE_FOUND',
    'REPOSITORY_CONTRACT_ONLY',
    'LIVE_INTEGRATION_VERIFIED',
];
foreach ($mappingStatuses as $mappingStatus) {
    $filtered = GoogleEngineEcosystemManager::listProducts($mappingStatus);
    $expectedCount = $status['technical_mapping_status_counts'][$mappingStatus] ?? -1;
    assertGoogleEngineTest(count($filtered) === $expectedCount, 'PHP status filter count mismatch: ' . $mappingStatus);
    foreach ($filtered as $filteredProduct) {
        assertGoogleEngineTest(
            ($filteredProduct['technical_mapping_status'] ?? null) === $mappingStatus,
            'PHP status filter returned a product with the wrong mapping status: ' . $mappingStatus
        );
    }
}
try {
    GoogleEngineEcosystemManager::listProducts('INVALID_STATUS');
    assertGoogleEngineTest(false, 'invalid product status must be rejected');
} catch (InvalidArgumentException $exception) {
    assertGoogleEngineTest($exception->getMessage() === 'INVALID_ENGINE_TECHNICAL_MAPPING_STATUS', 'invalid status error contract mismatch');
}

try {
    GoogleEngineEcosystemManager::listProducts(123);
    assertGoogleEngineTest(false, 'non-string product status must be rejected');
} catch (InvalidArgumentException $exception) {
    assertGoogleEngineTest($exception->getMessage() === 'INVALID_ENGINE_TECHNICAL_MAPPING_STATUS', 'non-string status error contract mismatch');
}

$normalized = GoogleEngineEcosystemManager::normalizeOperation([
    'operation_id' => '  offline-smoke  ',
    'operation_type' => '  INSPECT  ',
]);
assertGoogleEngineTest($normalized['operation_id'] === 'offline-smoke', 'operation ID normalization failed');
assertGoogleEngineTest($normalized['operation_type'] === 'INSPECT', 'operation type normalization failed');
assertGoogleEngineTest($normalized['execution_enabled'] === false, 'execution must remain disabled');

echo "GOOGLE ENGINE PHP TEST: PASS\n";
