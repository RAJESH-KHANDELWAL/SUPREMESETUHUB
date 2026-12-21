<?php
declare(strict_types=1);

/**
 * Catalog-only manager for Global Hotspot Core Ecosystem.
 * Does not change host networking or execute privileged operations.
 */
function global_hotspot_core_ecosystem_catalog(): array
{
    return [
        'ecosystem_id' => 'core.global_hotspot',
        'name' => 'Global Hotspot Core Ecosystem',
        'path' => 'backend/core/global_ecosystem/global_core_ecosystem/global_hotspot_core_ecosystem',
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
