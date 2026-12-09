<?php
/** Read-only STORAGE view of the canonical Google official source registry. */
declare(strict_types=1);

function google_storage___official_data_status(): array
{
    $directory = __DIR__;
    $registryPath = null;
    while ($directory !== dirname($directory)) {
        $candidate = $directory . '/global_ecosystem/google_ecosystem/official_source_registry.json';
        if (is_file($candidate)) { $registryPath = $candidate; break; }
        $directory = dirname($directory);
    }
    if ($registryPath === null) {
        throw new RuntimeException('Canonical Google official source registry not found');
    }

    $scopePath = __DIR__ . '/catalog_scope.json';
    $scope = json_decode((string) file_get_contents($scopePath), true, 512, JSON_THROW_ON_ERROR);
    $sourceIds = $scope['official_source_ids'] ?? null;
    if (!is_array($sourceIds) || $sourceIds === [] || count($sourceIds) !== count(array_unique($sourceIds))) {
        throw new RuntimeException('INVALID_STORAGE_OFFICIAL_SOURCE_SCOPE');
    }

    $registry = json_decode((string) file_get_contents($registryPath), true, 512, JSON_THROW_ON_ERROR);
    $allSources = $registry['sources'] ?? null;
    if (!is_array($allSources)) {
        throw new RuntimeException('INVALID_CANONICAL_GOOGLE_SOURCE_REGISTRY');
    }
    $byId = [];
    foreach ($allSources as $source) {
        if (is_array($source) && isset($source['id']) && is_string($source['id'])) {
            $byId[$source['id']] = $source;
        }
    }
    $sources = [];
    foreach ($sourceIds as $sourceId) {
        if (!is_string($sourceId) || trim($sourceId) === '' || !isset($byId[$sourceId])) {
            throw new RuntimeException('STORAGE_OFFICIAL_SOURCE_ID_MISSING');
        }
        $sources[] = $byId[$sourceId];
    }

    return [
        'provider' => 'Google',
        'domain' => 'storage',
        'source_registry_scope' => 'STORAGE_CURATED_SOURCE_VIEW',
        'official_source_count' => count($sources),
        'official_sources' => $sources,
        'classification_is_repository_defined' => true,
        'global_google_product_total' => null,
        'live_sync_performed' => false,
        'read_only' => true,
    ];
}
