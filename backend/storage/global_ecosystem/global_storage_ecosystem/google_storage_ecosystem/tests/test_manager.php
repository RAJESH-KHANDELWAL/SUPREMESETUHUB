<?php
declare(strict_types=1);

require_once __DIR__ . '/../manager.php';

function assertSameValue(mixed $expected, mixed $actual, string $message): void
{
    if ($expected !== $actual) {
        fwrite(STDERR, "GOOGLE STORAGE PHP TEST FAILED: {$message}\n");
        exit(1);
    }
}

$status = GoogleStorageEcosystemManager::status();
assertSameValue('Google', $status['provider'] ?? null, 'provider identity');
assertSameValue('STORAGE', $status['layer'] ?? null, 'layer identity');
assertSameValue('LocalJSONStore', $status['adapter'] ?? null, 'local adapter identity');
assertSameValue(false, $status['provider_cloud_connection_verified'] ?? null, 'no false cloud connection claim');
assertSameValue('AVAILABLE_LOCAL_METADATA_STORAGE', $status['official_catalog_snapshots'] ?? null, 'catalog snapshot status');
assertSameValue('safe-key_01.json', GoogleStorageEcosystemManager::validateRecordKey('safe-key_01.json'), 'valid key');

foreach (['', '../escape', 'folder/name', '.hidden'] as $invalid) {
    try {
        GoogleStorageEcosystemManager::validateRecordKey($invalid);
        fwrite(STDERR, "GOOGLE STORAGE PHP TEST FAILED: invalid key accepted\n");
        exit(1);
    } catch (InvalidArgumentException $expected) {
        // Expected contract rejection.
    }
}

require_once __DIR__ . '/../google_official_data/manager.php';
$officialData = google_storage___official_data_status();
assertSameValue('STORAGE_CURATED_SOURCE_VIEW', $officialData['source_registry_scope'] ?? null, 'curated Storage source view');
assertSameValue(6, $officialData['official_source_count'] ?? null, 'Storage official source count');
assertSameValue(6, count($officialData['official_sources'] ?? []), 'Storage official source list');
assertSameValue(false, $officialData['live_sync_performed'] ?? null, 'no live source sync');

echo "GOOGLE STORAGE PHP CONTRACT TESTS: PASS\n";
