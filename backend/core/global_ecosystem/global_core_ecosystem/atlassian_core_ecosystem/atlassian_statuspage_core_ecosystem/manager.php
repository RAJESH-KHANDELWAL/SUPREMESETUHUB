<?php
declare(strict_types=1);

/** Statuspage Core metadata facade; no API transport or live connection. */
final class AtlassianStatuspageCoreManager
{
    public static function product(): array
    {
        return [
            'provider' => 'atlassian',
            'product_id' => 'statuspage',
            'product_name' => 'Statuspage',
            'layer' => 'CORE',
            'core_path' => 'backend/core/global_ecosystem/global_core_ecosystem/atlassian_core_ecosystem/atlassian_statuspage_core_ecosystem',
            'live_connection_verified' => false,
        ];
    }
}
