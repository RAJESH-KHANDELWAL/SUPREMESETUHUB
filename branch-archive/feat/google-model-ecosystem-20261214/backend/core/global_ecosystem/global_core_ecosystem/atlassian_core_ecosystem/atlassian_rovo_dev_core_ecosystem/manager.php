<?php
declare(strict_types=1);

/** Rovo Dev Core metadata facade; no API transport or live connection. */
final class AtlassianRovoDevCoreManager
{
    public static function product(): array
    {
        return [
            'provider' => 'atlassian',
            'product_id' => 'rovo_dev',
            'product_name' => 'Rovo Dev',
            'layer' => 'CORE',
            'core_path' => 'backend/core/global_ecosystem/global_core_ecosystem/atlassian_core_ecosystem/atlassian_rovo_dev_core_ecosystem',
            'live_connection_verified' => false,
        ];
    }
}
