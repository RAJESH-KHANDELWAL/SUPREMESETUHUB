<?php
declare(strict_types=1);

/** Catalog-only manager; provider entries are not verified live integrations. */
function wifi_provider_ecosystem_catalog(): array
{
    return [
        'ecosystem_id' => 'provider.global_wifi',
        'name' => 'Global WiFi Provider Ecosystem',
        'path' => 'backend/provider/global_ecosystem/global_provider_ecosystem/wifi/global_ecosystem/global_wifi_provider_ecosystem',
        'status' => 'architecture_scaffold',
        'live_integration_verified' => false,
        'providers' => [
            'google',
            'android',
            'apple',
            'microsoft',
            'linux',
            'router',
            'hotspot',
            'public_wifi',
            'adapters',
            'integrations',
        ],
    ];
}
