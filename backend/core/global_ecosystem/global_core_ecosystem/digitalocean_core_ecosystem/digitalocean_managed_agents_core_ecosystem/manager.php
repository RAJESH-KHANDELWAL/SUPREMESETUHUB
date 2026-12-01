<?php
declare(strict_types=1);

/** DigitalOcean product CORE metadata facade; no provider calls. */
final class DigitalOceanProductCoreManager
{
    public static function metadata(): array
    {
        return [
            'provider' => 'digitalocean',
            'product_id' => 'managed-agents',
            'product_name' => 'Managed Agents',
            'category' => 'ai_native_cloud',
            'ecosystem_type' => 'core',
            'catalog_only' => true,
            'live_connection_verified' => false,
        ];
    }
}
