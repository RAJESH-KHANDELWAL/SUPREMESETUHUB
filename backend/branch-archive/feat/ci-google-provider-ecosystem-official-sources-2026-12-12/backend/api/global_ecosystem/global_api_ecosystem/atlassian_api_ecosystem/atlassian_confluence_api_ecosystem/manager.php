<?php
declare(strict_types=1);

/** Confluence Cloud API catalog facade. This class does not make remote API calls. */
final class AtlassianConfluenceAPIManager
{
    public static function catalog(): array
    {
        return [
            'provider' => 'atlassian',
            'family' => 'Confluence Cloud',
            'layer' => 'API',
            'official_documentation' => 'https://developer.atlassian.com/cloud/confluence/rest/',
            'documentation_status' => 'OFFICIAL_DOCUMENTATION_INDEXED',
            'live_connection_verified' => false,
            'api_calls_performed' => 0,
        ];
    }
}
