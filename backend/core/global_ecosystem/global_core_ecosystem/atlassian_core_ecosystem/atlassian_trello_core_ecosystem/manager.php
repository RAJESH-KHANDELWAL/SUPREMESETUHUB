<?php
declare(strict_types=1);

/** Trello Core metadata facade; no API transport or live connection. */
final class AtlassianTrelloCoreManager
{
    public static function product(): array
    {
        return [
            'provider' => 'atlassian',
            'product_id' => 'trello',
            'product_name' => 'Trello',
            'layer' => 'CORE',
            'core_path' => 'backend/core/global_ecosystem/global_core_ecosystem/atlassian_core_ecosystem/atlassian_trello_core_ecosystem',
            'live_connection_verified' => false,
        ];
    }
}
