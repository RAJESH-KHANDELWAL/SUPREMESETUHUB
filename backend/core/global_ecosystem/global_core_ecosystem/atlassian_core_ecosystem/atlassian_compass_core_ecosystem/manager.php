<?php
declare(strict_types=1);

/** Compass Core metadata facade; no API transport or live connection. */
final class AtlassianCompassCoreManager
{
    public static function product(): array
    {
        return [
            'provider' => 'atlassian',
            'product_id' => 'compass',
            'product_name' => 'Compass',
            'layer' => 'CORE',
            'core_path' => 'backend/core/global_ecosystem/global_core_ecosystem/atlassian_core_ecosystem/atlassian_compass_core_ecosystem',
            'live_connection_verified' => false,
        ];
    }
}
