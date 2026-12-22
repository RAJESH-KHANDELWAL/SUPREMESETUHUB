<?php
declare(strict_types=1);

/** Cloud Administration and Identity API catalog facade. This class does not make remote API calls. */
final class AtlassianAdminIdentityAPIManager
{
    public static function catalog(): array
    {
        return [
            'provider' => 'atlassian',
            'family' => 'Cloud Administration and Identity',
            'layer' => 'API',
            'official_documentation' => 'https://developer.atlassian.com/cloud/admin/',
            'documentation_status' => 'OFFICIAL_DOCUMENTATION_INDEXED',
            'live_connection_verified' => false,
            'api_calls_performed' => 0,
        ];
    }
}
