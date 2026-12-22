<?php
declare(strict_types=1);

require_once __DIR__ . '/../../manager.php';

$catalog = config_wifi_ecosystem_catalog();
if (($catalog['ecosystem_id'] ?? null) !== 'config.global_wifi') {
    throw new RuntimeException('Unexpected Global WiFi Config Ecosystem ecosystem ID.');
}
if (($catalog['status'] ?? null) !== 'architecture_scaffold') {
    throw new RuntimeException('Unexpected Global WiFi Config Ecosystem status.');
}
if (($catalog['live_integration_verified'] ?? true) !== false) {
    throw new RuntimeException('Global WiFi Config Ecosystem must not claim a live integration.');
}
$entries = $catalog['capabilities'] ?? [];
if (!in_array('network_config', $entries, true)) {
    throw new RuntimeException('Expected network_config entry is missing.');
}
echo 'Global WiFi Config Ecosystem PHP contract checks passed.' . PHP_EOL;
