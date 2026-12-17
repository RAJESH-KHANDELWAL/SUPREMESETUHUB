<?php
declare(strict_types=1);

$repoRoot = dirname(__DIR__, 7);
require_once $repoRoot . '/backend/storage/global_ecosystem/global_storage_ecosystem/google_storage_ecosystem/manager.php';

if (!class_exists('GoogleStorageEcosystemManager')) {
    throw new RuntimeException('Google Storage PHP manager was not loaded.');
}
$status = GoogleStorageEcosystemManager::status();
if (($status['provider'] ?? null) !== 'Google' || ($status['layer'] ?? null) !== 'STORAGE') {
    throw new RuntimeException('Google Storage manager identity mismatch.');
}
if (($status['google_cloud_connection_verified'] ?? null) !== false) {
    throw new RuntimeException('Google Storage must not claim a live Google Cloud connection.');
}
if (GoogleStorageEcosystemManager::validateRecordKey('google-catalog_01') !== 'google-catalog_01') {
    throw new RuntimeException('Valid Google Storage record key was rejected.');
}
try {
    GoogleStorageEcosystemManager::validateRecordKey('../escape');
    throw new RuntimeException('Unsafe Google Storage record key was accepted.');
} catch (InvalidArgumentException $expected) {
    // Expected validation result.
}
echo "GOOGLE STORAGE PHP TESTS: PASS\\n";
