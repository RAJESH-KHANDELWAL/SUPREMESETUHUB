<?php
declare(strict_types=1);

/** Jira Align Core metadata facade; no API transport or live connection. */
final class AtlassianJiraAlignCoreManager
{
    public static function product(): array
    {
        return [
            'provider' => 'atlassian',
            'product_id' => 'jira_align',
            'product_name' => 'Jira Align',
            'layer' => 'CORE',
            'core_path' => 'backend/core/global_ecosystem/global_core_ecosystem/atlassian_core_ecosystem/atlassian_jira_align_core_ecosystem',
            'live_connection_verified' => false,
        ];
    }
}
