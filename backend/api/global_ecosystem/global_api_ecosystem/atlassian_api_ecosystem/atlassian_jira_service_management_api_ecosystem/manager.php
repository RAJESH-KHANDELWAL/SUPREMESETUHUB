<?php
declare(strict_types=1);

/** Jira Service Management API catalog facade. This class does not make remote API calls. */
final class AtlassianJiraServiceManagementAPIManager
{
    public static function catalog(): array
    {
        return [
            'provider' => 'atlassian',
            'family' => 'Jira Service Management',
            'layer' => 'API',
            'official_documentation' => 'https://developer.atlassian.com/cloud/jira/service-desk/rest/',
            'documentation_status' => 'OFFICIAL_DOCUMENTATION_INDEXED',
            'live_connection_verified' => false,
            'api_calls_performed' => 0,
        ];
    }
}
