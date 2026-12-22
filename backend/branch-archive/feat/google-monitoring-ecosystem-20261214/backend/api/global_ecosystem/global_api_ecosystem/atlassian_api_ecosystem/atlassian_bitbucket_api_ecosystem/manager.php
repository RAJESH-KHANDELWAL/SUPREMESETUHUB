<?php
declare(strict_types=1);

/** Bitbucket Cloud API catalog facade. This class does not make remote API calls. */
final class AtlassianBitbucketAPIManager
{
    public static function catalog(): array
    {
        return [
            'provider' => 'atlassian',
            'family' => 'Bitbucket Cloud',
            'layer' => 'API',
            'official_documentation' => 'https://developer.atlassian.com/cloud/bitbucket/rest/',
            'documentation_status' => 'OFFICIAL_DOCUMENTATION_INDEXED',
            'live_connection_verified' => false,
            'api_calls_performed' => 0,
        ];
    }
}
