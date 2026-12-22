<?php
declare(strict_types=1);

/** Jira Product Discovery Core metadata facade; no API transport or live connection. */
final class AtlassianJiraProductDiscoveryCoreManager
{
    public static function product(): array
    {
        return [
            'provider' => 'atlassian',
            'product_id' => 'jira_product_discovery',
            'product_name' => 'Jira Product Discovery',
            'layer' => 'CORE',
            'core_path' => 'backend/core/global_ecosystem/global_core_ecosystem/atlassian_core_ecosystem/atlassian_jira_product_discovery_core_ecosystem',
            'live_connection_verified' => false,
        ];
    }
}
