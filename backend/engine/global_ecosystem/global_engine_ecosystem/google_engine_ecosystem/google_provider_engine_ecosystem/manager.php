<?php
declare(strict_types=1);

/** Offline, read-only Google Provider ENGINE official-source registry. */
function google_provider_engine_official_data_status(): array
{
    $path = __DIR__ . '/official_sources.json';
    if (!is_file($path)) {
        throw new RuntimeException('GOOGLE_PROVIDER_ENGINE_OFFICIAL_SOURCES_MISSING');
    }
    $data = json_decode((string) file_get_contents($path), true, 512, JSON_THROW_ON_ERROR);
    if (($data['provider'] ?? null) !== 'Google' || ($data['repository_layer'] ?? null) !== 'ENGINE') {
        throw new RuntimeException('GOOGLE_PROVIDER_ENGINE_DATA_REQUIRED');
    }
    if (($data['official_google_taxonomy'] ?? null) !== false) {
        throw new RuntimeException('REPOSITORY_CLASSIFICATION_MUST_NOT_CLAIM_GOOGLE_TAXONOMY');
    }
    $allowedHosts = ['docs.cloud.google.com', 'cloud.google.com'];
    $seen = [];
    foreach (($data['sources'] ?? []) as $index => $source) {
        foreach (['id', 'title', 'url', 'source_owner', 'source_type', 'engine_area', 'evidence_scope'] as $field) {
            if (!isset($source[$field]) || !is_string($source[$field]) || trim($source[$field]) === '') {
                throw new RuntimeException('INCOMPLETE_SOURCE_RECORD:' . $index);
            }
        }
        $host = parse_url($source['url'], PHP_URL_HOST);
        if ($source['source_owner'] !== 'Google' || parse_url($source['url'], PHP_URL_SCHEME) !== 'https' || !in_array($host, $allowedHosts, true)) {
            throw new RuntimeException('NON_OFFICIAL_GOOGLE_SOURCE:' . $index);
        }
        if (isset($seen[$source['id']])) {
            throw new RuntimeException('DUPLICATE_SOURCE_ID:' . $source['id']);
        }
        $seen[$source['id']] = true;
    }
    $sources = $data['sources'] ?? [];
    if ($sources === []) {
        throw new RuntimeException('GOOGLE_OFFICIAL_SOURCES_REQUIRED');
    }
    return [
        'provider' => 'Google',
        'repository_layer' => 'ENGINE',
        'official_source_count' => count($sources),
        'official_sources' => $sources,
        'official_google_taxonomy' => false,
        'repository_or_ci_data_included' => false,
        'network_access_performed' => false,
        'live_engine_connection_verified' => false,
        'read_only' => true,
    ];
}
