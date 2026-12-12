<?php
declare(strict_types=1);

/** Confluence Core metadata interoperability facade. No provider API transport. */
final class AtlassianConfluenceCoreManager
{
    public static function metadata(): array
    {
        return [
            'provider' => 'atlassian',
            'product_family' => 'Confluence',
            'layer' => 'CORE',
            'core_path' => 'backend/core/global_ecosystem/global_core_ecosystem/atlassian_core_ecosystem/atlassian_confluence_core_ecosystem',
            'api_path' => 'backend/api/global_ecosystem/global_api_ecosystem/atlassian_api_ecosystem/atlassian_confluence_api_ecosystem',
            'live_connection_verified' => false,
        ];
    }
}
