<?php
declare(strict_types=1);

require_once __DIR__ . '/../../manager.php';

$catalog = wifi_provider_ecosystem_catalog();
if (($catalog['ecosystem_id'] ?? null) !== 'provider.global_wifi') {
    throw new RuntimeException('Unexpected Global WiFi Provider Ecosystem ecosystem ID.');
}
if (($catalog['status'] ?? null) !== 'architecture_scaffold') {
    throw new RuntimeException('Unexpected Global WiFi Provider Ecosystem status.');
}
if (($catalog['live_integration_verified'] ?? true) !== false) {
    throw new RuntimeException('Global WiFi Provider Ecosystem must not claim a live integration.');
}
$entries = $catalog['providers'] ?? [];
if (!in_array('android', $entries, true)) {
    throw new RuntimeException('Expected android entry is missing.');
}
echo 'Global WiFi Provider Ecosystem PHP contract checks passed.' . PHP_EOL;
