<?php
declare(strict_types=1);

require_once __DIR__ . '/../../manager.php';

$catalog = engine_wifi_ecosystem_catalog();
if (($catalog['ecosystem_id'] ?? null) !== 'engine.global_wifi') {
    throw new RuntimeException('Unexpected Global WiFi Engine Ecosystem ecosystem ID.');
}
if (($catalog['status'] ?? null) !== 'architecture_scaffold') {
    throw new RuntimeException('Unexpected Global WiFi Engine Ecosystem status.');
}
if (($catalog['live_integration_verified'] ?? true) !== false) {
    throw new RuntimeException('Global WiFi Engine Ecosystem must not claim a live integration.');
}
$entries = $catalog['capabilities'] ?? [];
if (!in_array('discovery', $entries, true)) {
    throw new RuntimeException('Expected discovery entry is missing.');
}
echo 'Global WiFi Engine Ecosystem PHP contract checks passed.' . PHP_EOL;
