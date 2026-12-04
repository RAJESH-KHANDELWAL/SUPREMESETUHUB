<?php
declare(strict_types=1);

/** Loom Core metadata facade; no API transport or live connection. */
final class AtlassianLoomCoreManager
{
    public static function product(): array
    {
        return [
            'provider' => 'atlassian',
            'product_id' => 'loom',
            'product_name' => 'Loom',
            'layer' => 'CORE',
            'core_path' => 'backend/core/global_ecosystem/global_core_ecosystem/atlassian_core_ecosystem/atlassian_loom_core_ecosystem',
            'live_connection_verified' => false,
        ];
    }
}
