<?php
/**
 * Read-only SERVER view of the canonical Google official source registry.
 */
function google_server_official_data_status(): array
{
    $domain = 'server';
    $registryPath = null;
    $directory = __DIR__;

    while ($directory !== dirname($directory)) {
        $candidate = $directory . '/global_ecosystem/google_ecosystem/official_source_registry.json';
        if (is_file($candidate)) {
            $registryPath = $candidate;
            break;
        }
        $directory = dirname($directory);
    }

    if ($registryPath === null) {
        throw new RuntimeException('Canonical Google official source registry not found');
    }

    $registry = json_decode((string) file_get_contents($registryPath), true, 512, JSON_THROW_ON_ERROR);
    $sources = $registry['sources'] ?? [];

    return [
        'provider' => 'Google',
        'domain' => $domain,
        'official_source_count' => count($sources),
        'official_sources' => $sources,
        'classification_is_repository_defined' => true,
        'global_google_product_total' => null,
        'live_sync_performed' => false,
        'read_only' => true,
    ];
}
