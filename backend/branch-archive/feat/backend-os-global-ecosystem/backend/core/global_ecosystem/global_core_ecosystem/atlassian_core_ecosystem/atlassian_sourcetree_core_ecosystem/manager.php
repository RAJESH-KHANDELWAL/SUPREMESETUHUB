<?php
declare(strict_types=1);

/** Sourcetree Core metadata facade; no API transport or live connection. */
final class AtlassianSourcetreeCoreManager
{
    public static function product(): array
    {
        return [
            'provider' => 'atlassian',
            'product_id' => 'sourcetree',
            'product_name' => 'Sourcetree',
            'layer' => 'CORE',
            'core_path' => 'backend/core/global_ecosystem/global_core_ecosystem/atlassian_core_ecosystem/atlassian_sourcetree_core_ecosystem',
            'live_connection_verified' => false,
        ];
    }
}
