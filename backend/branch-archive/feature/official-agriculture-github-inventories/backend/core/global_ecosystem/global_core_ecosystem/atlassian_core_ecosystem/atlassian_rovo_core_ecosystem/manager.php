<?php
declare(strict_types=1);

/** Rovo Core metadata facade; no API transport or live connection. */
final class AtlassianRovoCoreManager
{
    public static function product(): array
    {
        return [
            'provider' => 'atlassian',
            'product_id' => 'rovo',
            'product_name' => 'Rovo',
            'layer' => 'CORE',
            'core_path' => 'backend/core/global_ecosystem/global_core_ecosystem/atlassian_core_ecosystem/atlassian_rovo_core_ecosystem',
            'live_connection_verified' => false,
        ];
    }
}
