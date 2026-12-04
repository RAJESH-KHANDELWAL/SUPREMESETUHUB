<?php
declare(strict_types=1);

/** Jira Cloud Platform API catalog facade. This class does not make remote API calls. */
final class AtlassianJiraAPIManager
{
    public static function catalog(): array
    {
        return [
            'provider' => 'atlassian',
            'family' => 'Jira Cloud Platform',
            'layer' => 'API',
            'official_documentation' => 'https://developer.atlassian.com/cloud/jira/platform/rest/v3/',
            'documentation_status' => 'OFFICIAL_DOCUMENTATION_INDEXED',
            'live_connection_verified' => false,
            'api_calls_performed' => 0,
        ];
    }
}
