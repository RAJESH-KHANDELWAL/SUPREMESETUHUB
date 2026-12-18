<?php
/** Offline, read-only validator for Google-owned provider catalogue data. */
function google_provider_read_json(string $filename): array {
    $raw = file_get_contents(__DIR__ . '/' . $filename);
    $value = json_decode($raw === false ? '' : $raw, true);
    if (!is_array($value)) {
        throw new RuntimeException('INVALID_JSON_OBJECT:' . $filename);
    }
    return $value;
}

function google_provider_validate(): array {
    $allowedHosts = ['about.google', 'developers.google.com', 'cloud.google.com', 'docs.cloud.google.com', 'google.com'];
    $sourceDoc = google_provider_read_json('official_sources.json');
    $catalog = google_provider_read_json('provider_catalog.json');
    if (($sourceDoc['provider'] ?? null) !== 'Google' || ($catalog['provider'] ?? null) !== 'Google') {
        throw new RuntimeException('PROVIDER_MUST_BE_GOOGLE');
    }
    $sources = $sourceDoc['sources'] ?? null;
    $records = $catalog['records'] ?? null;
    if (!is_array($sources) || count($sources) === 0) {
        throw new RuntimeException('OFFICIAL_GOOGLE_SOURCES_REQUIRED');
    }
    if (!is_array($records)) {
        throw new RuntimeException('PROVIDER_RECORDS_MUST_BE_A_LIST');
    }
    $sourceIds = [];
    foreach ($sources as $source) {
        if (($source['owner'] ?? null) !== 'Google') {
            throw new RuntimeException('NON_GOOGLE_SOURCE_REJECTED');
        }
        $host = parse_url($source['url'] ?? '', PHP_URL_HOST);
        $scheme = parse_url($source['url'] ?? '', PHP_URL_SCHEME);
        $id = $source['source_id'] ?? '';
        if ($id === '' || $scheme !== 'https' || !in_array($host, $allowedHosts, true)) {
            throw new RuntimeException('INVALID_OFFICIAL_GOOGLE_SOURCE');
        }
        $sourceIds[$id] = true;
    }
    $seen = [];
    foreach ($records as $record) {
        $name = $record['official_name'] ?? '';
        $host = parse_url($record['official_url'] ?? '', PHP_URL_HOST);
        $scheme = parse_url($record['official_url'] ?? '', PHP_URL_SCHEME);
        $refs = $record['source_ids'] ?? [];
        if ($name === '' || isset($seen[$name])) {
            throw new RuntimeException('MISSING_OR_DUPLICATE_OFFICIAL_NAME');
        }
        if ($scheme !== 'https' || !in_array($host, $allowedHosts, true)) {
            throw new RuntimeException('NON_GOOGLE_PRODUCT_URL_REJECTED');
        }
        if (!is_array($refs) || count($refs) === 0) {
            throw new RuntimeException('PRODUCT_SOURCE_REFERENCE_INVALID');
        }
        foreach ($refs as $ref) {
            if (!isset($sourceIds[$ref])) {
                throw new RuntimeException('PRODUCT_SOURCE_REFERENCE_INVALID');
            }
        }
        if (!in_array($record['lifecycle_status'] ?? '', ['unknown','preview','generally_available','deprecated','retired'], true)) {
            throw new RuntimeException('UNSUPPORTED_LIFECYCLE_VALUE');
        }
        if (!in_array($record['country_availability'] ?? '', ['unknown','global','country_specific'], true)) {
            throw new RuntimeException('UNSUPPORTED_AVAILABILITY_VALUE');
        }
        $seen[$name] = true;
    }
    return [
        'provider' => 'Google',
        'status' => 'official_source_catalog_valid',
        'source_count' => count($sources),
        'record_count' => count($records),
        'inventory_scope' => $catalog['inventory_scope'] ?? null,
        'completeness' => $catalog['completeness'] ?? null,
        'live_google_connection_verified' => false
    ];
}

if (PHP_SAPI === 'cli' && realpath($_SERVER['SCRIPT_FILENAME'] ?? '') === __FILE__) {
    echo json_encode(google_provider_validate(), JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES) . PHP_EOL;
}
