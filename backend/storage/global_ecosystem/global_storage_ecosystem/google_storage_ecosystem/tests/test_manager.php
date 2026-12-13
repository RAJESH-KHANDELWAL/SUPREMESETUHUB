<?php
declare(strict_types=1);

/**
 * Standalone PHP contract test for the Google Storage manager facade.
 * Run with: php backend/storage/.../tests/test_manager.php
 */

require_once dirname(__DIR__) . '/manager.php';

function assertStorageContract(bool $condition, string $message): void
{
    if (!$condition) {
        fwrite(STDERR, "GOOGLE STORAGE PHP CONTRACT FAIL: {$message}\n");
        exit(1);
    }
}

$status = GoogleStorageEcosystemManager::status();
assertStorageContract(($status['provider'] ?? null) === 'Google', 'provider must be Google');
assertStorageContract(($status['layer'] ?? null) === 'STORAGE', 'layer must be STORAGE');
assertStorageContract(($status['ecosystem'] ?? null) === GoogleStorageEcosystemManager::NAME, 'ecosystem name must match manager');
assertStorageContract(($status['root_path'] ?? null) === GoogleStorageEcosystemManager::ROOT_PATH, 'root path must match manager');
assertStorageContract(($status['google_cloud_connection_verified'] ?? null) === false, 'must not claim a live Google Cloud connection');
$catalog = $status['catalog_validation'] ?? [];
assertStorageContract(($catalog['valid'] ?? false) === true, 'PHP catalog validation must pass');
assertStorageContract(($catalog['indexed_folder_count'] ?? 0) === 184, 'all 184 indexed category folders must be present');
assertStorageContract(($catalog['missing_category_directories'] ?? null) === [], 'no indexed category folder may be missing');
assertStorageContract(($catalog['supplemental_folder_count'] ?? 0) === 20, 'all 20 supplemental namespaces must be indexed');
assertStorageContract(($catalog['actual_folder_count'] ?? 0) === 204, 'all 204 canonical and supplemental folders must exist');
assertStorageContract(($catalog['missing_supplemental_folders'] ?? null) === [], 'no supplemental folder may be missing');
assertStorageContract(($catalog['missing_supplemental_scaffolds'] ?? null) === [], 'all supplemental scaffold files must exist');
assertStorageContract(($catalog['unclassified_actual_folders'] ?? null) === [], 'all package folders must be classified');

$phpMetadata = require dirname(__DIR__) . '/php/google_storage_ecosystem.php';
assertStorageContract(($phpMetadata['supplemental_index_file'] ?? null) === 'supplemental_storage_namespaces.json', 'PHP metadata must name the supplemental index');
assertStorageContract(($phpMetadata['supplemental_folder_count'] ?? 0) === 20, 'PHP metadata must report 20 supplemental namespaces');
assertStorageContract(($phpMetadata['actual_package_folder_count'] ?? 0) === 204, 'PHP metadata must report 204 package folders');

assertStorageContract(
    GoogleStorageEcosystemManager::validateRecordKey('catalog-item_01.v1') === 'catalog-item_01.v1',
    'valid record keys must be preserved'
);

$rejected = false;
try {
    GoogleStorageEcosystemManager::validateRecordKey('../unsafe');
} catch (InvalidArgumentException $exception) {
    $rejected = $exception->getMessage() === 'INVALID_STORAGE_RECORD_KEY';
}
assertStorageContract($rejected, 'unsafe record keys must be rejected');

echo "GOOGLE STORAGE PHP CONTRACT: PASS\n";
