<?php
declare(strict_types=1);
require_once __DIR__ . '/../../service_contracts.php';

$services = global_hotspot_linux_service_definitions();
assert(count($services) === 4);
assert(array_column($services, 'service') === ['hostapd', 'dnsmasq', 'nftables', 'systemd']);

$valid = global_hotspot_validate_uplink_plan('failover', 'wlan0', [
    ['interface' => 'wlan1', 'priority' => 1, 'enabled' => true],
    ['interface' => 'eth0', 'priority' => 2, 'enabled' => true],
]);
assert($valid['mode'] === 'failover');

$rejected = false;
try {
    global_hotspot_validate_uplink_plan('failover', 'wlan0', [
        ['interface' => 'wlan0', 'priority' => 1, 'enabled' => true],
    ]);
} catch (InvalidArgumentException $exception) {
    $rejected = true;
}
assert($rejected);

$rejected = false;
try {
    global_hotspot_validate_uplink_plan('failover', 'wlan0', [
        ['interface' => 'wlan1', 'priority' => 1, 'enabled' => true],
        ['interface' => 'eth0', 'priority' => 1, 'enabled' => true],
    ]);
} catch (InvalidArgumentException $exception) {
    $rejected = true;
}
assert($rejected);
