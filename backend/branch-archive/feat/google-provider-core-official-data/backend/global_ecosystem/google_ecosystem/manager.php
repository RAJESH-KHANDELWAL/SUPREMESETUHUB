<?php
/**
 * Read-only manager for the provider-level Google ecosystem.
 *
 * This manager reports repository inventory metadata only. It does not claim
 * live Google API connectivity or fetch remote catalogs.
 */
declare(strict_types=1);

final class GoogleEcosystemManager
{
    public const NAME = 'GOOGLE ECOSYSTEM';
    public const PROVIDER = 'Google';
    public const ROOT_PATH = 'backend/global_ecosystem/google_ecosystem';

    /** @return array<string, mixed> */
    public function status(): array
    {
        $catalogPath = __DIR__ . '/catalog.py';
        $inventoryPath = __DIR__ . '/official_inventory.py';

        return [
            'success' => true,
            'provider' => self::PROVIDER,
            'ecosystem' => self::NAME,
            'root_path' => self::ROOT_PATH,
            'catalog_index_file_present' => is_file($catalogPath),
            'official_inventory_file_present' => is_file($inventoryPath),
            'live_google_api_discovery_fetched' => false,
            'live_google_product_catalog_fetched' => false,
            'note' => 'Repository metadata only; no live Google connection is performed.',
        ];
    }
}
