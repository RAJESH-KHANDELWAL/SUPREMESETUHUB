<?php
declare(strict_types=1);

/** Read-only Google STORAGE catalogue contract. */
function google_storage_official_catalog_status(): array
{
    $manifestPath = __DIR__ . '/catalog_manifest.json';
    $raw = file_get_contents($manifestPath);
    if ($raw === false) {
        throw new RuntimeException('GOOGLE_STORAGE_CATALOG_MANIFEST_UNREADABLE');
    }

    $manifest = json_decode($raw, true, 512, JSON_THROW_ON_ERROR);
    if (($manifest['provider'] ?? null) !== 'GOOGLE'
        || ($manifest['layer'] ?? null) !== 'STORAGE') {
        throw new RuntimeException('INVALID_GOOGLE_STORAGE_CATALOG_MANIFEST');
    }

    return [
        'provider' => 'GOOGLE',
        'layer' => 'STORAGE',
        'package' => 'official_catalog',
        'official_sources' => $manifest['official_sources'] ?? [],
        'live_fetch_performed' => false,
        'live_connection_verified' => false,
    ];
}
