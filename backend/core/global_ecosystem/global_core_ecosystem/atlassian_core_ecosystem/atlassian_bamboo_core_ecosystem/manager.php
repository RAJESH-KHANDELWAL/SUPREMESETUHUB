<?php
declare(strict_types=1);

/** Bamboo Core metadata facade; no API transport or live connection. */
final class AtlassianBambooCoreManager
{
    public static function product(): array
    {
        return [
            'provider' => 'atlassian',
            'product_id' => 'bamboo',
            'product_name' => 'Bamboo',
            'layer' => 'CORE',
            'core_path' => 'backend/core/global_ecosystem/global_core_ecosystem/atlassian_core_ecosystem/atlassian_bamboo_core_ecosystem',
            'live_connection_verified' => false,
        ];
    }
}
