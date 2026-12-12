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
