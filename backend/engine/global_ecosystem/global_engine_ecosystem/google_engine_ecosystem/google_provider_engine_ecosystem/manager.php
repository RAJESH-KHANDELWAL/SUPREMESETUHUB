<?php
declare(strict_types=1);

/** Offline, read-only Google Provider ENGINE official-data contract. */
function google_provider_engine_official_data_status(): array
{
    $base = __DIR__;
    $data = json_decode((string) file_get_contents($base . '/official_sources.json'), true, 512, JSON_THROW_ON_ERROR);
    $serviceData = json_decode((string) file_get_contents($base . '/official_engine_services.json'), true, 512, JSON_THROW_ON_ERROR);
    $allowedHosts = ['docs.cloud.google.com', 'cloud.google.com'];
    if (($data['provider'] ?? null) !== 'Google' || ($data['repository_layer'] ?? null) !== 'ENGINE' || ($data['official_google_taxonomy'] ?? null) !== false) {
        throw new RuntimeException('GOOGLE_PROVIDER_ENGINE_SCOPE_INVALID');
    }
    $sources = $data['sources'] ?? [];
    $sourceIds = [];
    foreach ($sources as $index => $source) {
        foreach (['id', 'title', 'url', 'source_owner', 'source_type', 'engine_area', 'evidence_scope'] as $field) {
            if (!isset($source[$field]) || !is_string($source[$field]) || trim($source[$field]) === '') throw new RuntimeException('INCOMPLETE_SOURCE_RECORD:' . $index);
        }
        $host = parse_url($source['url'], PHP_URL_HOST);
        if ($source['source_owner'] !== 'Google' || parse_url($source['url'], PHP_URL_SCHEME) !== 'https' || !in_array($host, $allowedHosts, true)) throw new RuntimeException('NON_OFFICIAL_GOOGLE_SOURCE:' . $index);
        if (isset($sourceIds[$source['id']])) throw new RuntimeException('DUPLICATE_SOURCE_ID:' . $source['id']);
        $sourceIds[$source['id']] = true;
    }
    if (($serviceData['provider'] ?? null) !== 'Google' || ($serviceData['data_kind'] ?? null) !== 'official_public_service_reference') throw new RuntimeException('GOOGLE_OFFICIAL_ENGINE_SERVICE_DATA_REQUIRED');
    $services = $serviceData['services'] ?? [];
    $serviceIds = [];
    foreach ($services as $index => $service) {
        foreach (['service_id', 'name', 'description', 'official_source_url', 'source_owner'] as $field) {
            if (!isset($service[$field]) || !is_string($service[$field]) || trim($service[$field]) === '') throw new RuntimeException('INCOMPLETE_OFFICIAL_SERVICE_RECORD:' . $index);
        }
        $host = parse_url($service['official_source_url'], PHP_URL_HOST);
        if ($service['source_owner'] !== 'Google' || parse_url($service['official_source_url'], PHP_URL_SCHEME) !== 'https' || !in_array($host, $allowedHosts, true)) throw new RuntimeException('NON_OFFICIAL_GOOGLE_SERVICE_SOURCE:' . $index);
        if (isset($serviceIds[$service['service_id']])) throw new RuntimeException('DUPLICATE_OFFICIAL_SERVICE_ID:' . $service['service_id']);
        $serviceIds[$service['service_id']] = true;
    }
    if ($sources === [] || $services === []) throw new RuntimeException('GOOGLE_OFFICIAL_ENGINE_DATA_REQUIRED');
    return [
        'provider' => 'Google', 'repository_layer' => 'ENGINE',
        'official_source_count' => count($sources), 'official_sources' => $sources,
        'official_engine_service_count' => count($services), 'official_engine_services' => $services,
        'official_google_taxonomy' => false, 'repository_or_ci_data_included' => false,
        'network_access_performed' => false, 'live_engine_connection_verified' => false,
        'read_only' => true,
    ];
}
