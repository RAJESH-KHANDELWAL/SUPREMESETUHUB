<?php
declare(strict_types=1);

/**
 * Catalog-only manager for Global WiFi Core Ecosystem.
 * Does not scan networks or execute device/router operations.
 */
function core_wifi_ecosystem_catalog(): array
{
    return [
        'ecosystem_id' => 'core.global_wifi',
        'name' => 'Global WiFi Core Ecosystem',
        'path' => 'backend/core/global_ecosystem/global_core_ecosystem/global_wifi_core_ecosystem',
        'status' => 'architecture_scaffold',
        'live_integration_verified' => false,
        'capabilities' => [
            'control',
            'coordination',
            'contracts',
            'registry',
            'lifecycle',
            'governance',
            'service_interfaces',
        ],
    ];
}
