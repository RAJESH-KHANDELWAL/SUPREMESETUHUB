<?php
declare(strict_types=1);

/** Offline, read-only Google Provider STORAGE official-source registry. */
function google_provider_storage_official_data_status(): array
{
    $path = __DIR__ . '/official_sources.json';
    if (!is_file($path)) throw new RuntimeException('GOOGLE_PROVIDER_STORAGE_SOURCES_MISSING');
    $data = json_decode((string) file_get_contents($path), true, 512, JSON_THROW_ON_ERROR);
    if (($data['provider'] ?? null) !== 'Google' || ($data['repository_layer'] ?? null) !== 'STORAGE') {
        throw new RuntimeException('GOOGLE_PROVIDER_STORAGE_DATA_REQUIRED');
    }
    if (($data['official_google_taxonomy'] ?? null) !== false) {
        throw new RuntimeException('REPOSITORY_CLASSIFICATION_MUST_NOT_CLAIM_GOOGLE_TAXONOMY');
    }
    $allowed = ['cloud.google.com', 'developers.google.com', 'firebase.google.com'];
    $seen = [];
    $sources = $data['sources'] ?? [];
    foreach ($sources as $i => $source) {
        foreach (['id','title','url','source_owner','source_type','storage_area','evidence_scope'] as $field) {
            if (!isset($source[$field]) || !is_string($source[$field]) || trim($source[$field]) === '') {
                throw new RuntimeException('INCOMPLETE_STORAGE_SOURCE:' . $i);
            }
        }
        $host = parse_url($source['url'], PHP_URL_HOST);
        if (parse_url($source['url'], PHP_URL_SCHEME) !== 'https' || !in_array($host, $allowed, true)
            || !in_array($source['source_owner'], ['Google','Google Cloud'], true)) {
            throw new RuntimeException('NON_OFFICIAL_GOOGLE_STORAGE_SOURCE:' . $i);
        }
        if (isset($seen[$source['id']])) throw new RuntimeException('DUPLICATE_STORAGE_SOURCE_ID:' . $source['id']);
        $seen[$source['id']] = true;
    }
    if ($sources === []) throw new RuntimeException('GOOGLE_OFFICIAL_STORAGE_SOURCES_REQUIRED');
    return [
        'provider' => 'Google', 'repository_layer' => 'STORAGE',
        'official_source_count' => count($sources), 'official_sources' => $sources,
        'official_google_taxonomy' => false,
        'repository_or_ci_data_included' => false,
        'network_access_performed' => false,
        'live_storage_connection_verified' => false,
        'storage_operations_enabled' => false,
        'read_only' => true,
    ];
}
