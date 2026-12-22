<?php
declare(strict_types=1);

/** Metadata-only facade for Adobe-owned official API discovery sources. */
final class AdobeProviderAPIManager
{
    public const DATA_POLICY = 'ADOBE_OFFICIAL_PUBLIC_DATA_ONLY';

    private static function loadRegistry(): array
    {
        $path = __DIR__ . '/official_sources.json';
        if (!is_file($path)) {
            throw new RuntimeException('ADOBE_PROVIDER_REGISTRY_MISSING');
        }
        $data = json_decode((string) file_get_contents($path), true, 512, JSON_THROW_ON_ERROR);
        if (($data['provider'] ?? null) !== 'Adobe'
            || ($data['classification'] ?? null) !== 'adobe_owned_public_api_catalog_metadata_only') {
            throw new RuntimeException('ADOBE_PROVIDER_REGISTRY_INVALID');
        }
        return $data;
    }

    public static function status(): array
    {
        $registry = self::loadRegistry();
        return [
            'provider' => 'Adobe',
            'layer' => 'API',
            'source' => 'Adobe Developer API Catalog',
            'catalog_scope' => $registry['catalog_scope'],
            'data_policy' => self::DATA_POLICY,
            'official_source_count' => count($registry['sources'] ?? []),
            'network_request_performed' => false,
            'product_endpoint_catalogs_populated' => 0,
            'live_api_connection_verified' => false,
        ];
    }

    public static function listOfficialSources(): array
    {
        return array_values(self::loadRegistry()['sources'] ?? []);
    }
}
