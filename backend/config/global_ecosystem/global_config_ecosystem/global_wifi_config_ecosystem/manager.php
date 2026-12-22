<?php
declare(strict_types=1);

/**
 * Catalog-only manager for Global WiFi Config Ecosystem.
 * Does not scan networks or execute device/router operations.
 */
function config_wifi_ecosystem_catalog(): array
{
    return [
        'ecosystem_id' => 'config.global_wifi',
        'name' => 'Global WiFi Config Ecosystem',
        'path' => 'backend/config/global_ecosystem/global_config_ecosystem/global_wifi_config_ecosystem',
        'status' => 'architecture_scaffold',
        'live_integration_verified' => false,
        'capabilities' => [
            'network_config',
            'device_config',
            'router_config',
            'security_config',
            'authentication_config',
            'policy_config',
            'backup_config',
            'validation',
        ],
    ];
}
