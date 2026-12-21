<?php
declare(strict_types=1);

require_once __DIR__ . '/../../manager.php';

$catalog = global_hotspot_core_ecosystem_catalog();
assert($catalog['ecosystem_id'] === 'core.global_hotspot');
assert($catalog['name'] === 'Global Hotspot Core Ecosystem');
assert($catalog['live_integration_verified'] === false);
assert(in_array('lifecycle', $catalog['capabilities'], true));

$config = [
    'ssid' => 'SetuHub',
    'country_code' => 'IN',
    'wireless_interface' => 'wlan0',
    'uplink_interfaces' => ['eth0', 'wwan0'],
];
assert(global_hotspot_core_validate_config($config) === $config);
assert(global_hotspot_core_transition('stopped', 'starting') === 'starting');

$rejected = false;
try {
    global_hotspot_core_transition('running', 'starting');
} catch (InvalidArgumentException $exception) {
    $rejected = true;
}
assert($rejected);

$rejectedConfig = $config;
$rejectedConfig['uplink_interfaces'] = ['wlan0'];
$rejected = false;
try {
    global_hotspot_core_validate_config($rejectedConfig);
} catch (InvalidArgumentException $exception) {
    $rejected = true;
}
assert($rejected);
