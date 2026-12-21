<?php
declare(strict_types=1);
$root = dirname(__DIR__, 3);
$base = $root . '/hotspot/global_ecosystem/global_hotspot_ecosystem/backend_global_hotspot_ecosystem';
$required = [
    $base . '/README.md',
    $base . '/manager.py',
    $base . '/config.py',
    $base . '/api.py',
    $base . '/service.py',
    $base . '/config.example.json',
];
$missing = array_values(array_filter($required, static fn(string $p): bool => !is_file($p)));
if ($missing !== []) {
    fwrite(STDERR, "Missing Backend Global Hotspot files:\n" . implode("\n", $missing) . "\n");
    exit(1);
}
$config = json_decode((string) file_get_contents($base . '/config.example.json'), true);
if (!is_array($config) || ($config['uplink_mode'] ?? null) !== 'auto' ||
    ($config['uplink_priority'] ?? null) !== ['ethernet', 'wifi']) {
    fwrite(STDERR, "Invalid Hotspot example configuration.\n");
    exit(1);
}
echo "Backend Global Hotspot tests: PASS\n";
