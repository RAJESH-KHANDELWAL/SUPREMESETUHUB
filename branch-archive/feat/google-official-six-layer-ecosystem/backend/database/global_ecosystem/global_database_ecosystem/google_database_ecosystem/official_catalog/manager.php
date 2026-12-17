<?php
declare(strict_types=1);
/** Read-only Google DATABASE catalogue contract. */
function google_database_official_catalog_status(): array {
    $manifest = json_decode((string) file_get_contents(__DIR__ . '/catalog_manifest.json'), true, 512, JSON_THROW_ON_ERROR);
    if (($manifest['provider'] ?? null) !== 'GOOGLE' || ($manifest['layer'] ?? null) !== 'DATABASE') {
        throw new RuntimeException('INVALID_GOOGLE_DATABASE_CATALOG_MANIFEST');
    }
    return [
        'provider' => 'GOOGLE',
        'layer' => 'DATABASE',
        'package' => 'official_catalog',
        'official_sources' => $manifest['official_sources'],
        'live_fetch_performed' => false,
        'live_connection_verified' => false,
    ];
}
