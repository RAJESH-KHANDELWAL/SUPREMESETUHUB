<?php
declare(strict_types=1);

require_once __DIR__ . '/../../manager.php';

$catalog = core_wifi_ecosystem_catalog();
if (($catalog['ecosystem_id'] ?? null) !== 'core.global_wifi') {
    throw new RuntimeException('Unexpected Global WiFi Core Ecosystem ecosystem ID.');
}
if (($catalog['status'] ?? null) !== 'architecture_scaffold') {
    throw new RuntimeException('Unexpected Global WiFi Core Ecosystem status.');
}
if (($catalog['live_integration_verified'] ?? true) !== false) {
    throw new RuntimeException('Global WiFi Core Ecosystem must not claim a live integration.');
}
$entries = $catalog['capabilities'] ?? [];
if (!in_array('control', $entries, true)) {
    throw new RuntimeException('Expected control entry is missing.');
}
echo 'Global WiFi Core Ecosystem PHP contract checks passed.' . PHP_EOL;
