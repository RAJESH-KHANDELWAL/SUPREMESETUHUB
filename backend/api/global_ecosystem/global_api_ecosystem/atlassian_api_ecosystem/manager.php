<?php
declare(strict_types=1);

/** PHP interoperability facade for the Atlassian API catalog; no API requests are made. */
final class AtlassianAPIEcosystemManager
{
    public static function hierarchy(): array
    {
        return [
            'provider' => 'Atlassian',
            'provider_api_work' => 'Official product REST APIs, GraphQL APIs and platform services',
            'ecosystem_id' => 'ATLASSIAN-API-ECOSYSTEM',
            'api_path' => 'backend/api/global_ecosystem/global_api_ecosystem/atlassian_api_ecosystem',
            'live_connection_verified' => false,
            'api_calls_performed' => 0,
        ];
    }
}
