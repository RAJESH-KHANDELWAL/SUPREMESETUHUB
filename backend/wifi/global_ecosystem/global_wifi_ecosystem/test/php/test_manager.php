<?php
declare(strict_types=1);

require_once __DIR__ . '/../../manager.php';

$catalog = wifi_wifi_ecosystem_catalog();
if (($catalog['live_integration_verified'] ?? true) !== false) {
    throw new RuntimeException('WiFi scaffold must not claim live integration.');
}
if (!in_array('discovery', $catalog['capabilities'], true)) {
    throw new RuntimeException('WiFi discovery capability is missing.');
}
echo "WiFi PHP catalog checks passed.\n";
