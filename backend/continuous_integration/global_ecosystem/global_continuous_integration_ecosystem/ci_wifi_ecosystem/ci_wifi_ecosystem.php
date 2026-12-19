<?php
declare(strict_types=1);
/** Canonical WiFi ecosystem PHP contract-test runner. */
$root = dirname(__DIR__, 5);
$tests = [
    'wifi' => 'backend/wifi/global_ecosystem/global_wifi_ecosystem/test/php/test_manager.php',
    'core' => 'backend/core/global_ecosystem/global_core_ecosystem/global_wifi_core_ecosystem/test/php/test_manager.php',
    'engine' => 'backend/engine/global_ecosystem/global_engine_ecosystem/global_wifi_engine_ecosystem/test/php/test_manager.php',
    'config' => 'backend/config/global_ecosystem/global_config_ecosystem/global_wifi_config_ecosystem/test/php/test_manager.php',
    'provider' => 'backend/provider/global_ecosystem/global_provider_ecosystem/global_wifi_provider_ecosystem/test/php/test_manager.php',
];
$selected = $argv[1] ?? 'all';
if ($selected !== 'all' && !array_key_exists($selected, $tests)) {
    fwrite(STDERR, "Usage: php ci_wifi_ecosystem.php [all|wifi|core|engine|config|provider]\n");
    exit(2);
}
$names = $selected === 'all' ? array_keys($tests) : [$selected];
foreach ($names as $name) {
    $path = $root . '/' . $tests[$name];
    if (!is_file($path)) {
        fwrite(STDERR, "Required WiFi PHP test missing: {$tests[$name]}\n");
        exit(2);
    }
    passthru(escapeshellarg(PHP_BINARY) . ' -l ' . escapeshellarg($path), $lintStatus);
    if ($lintStatus !== 0) exit($lintStatus);
    passthru(escapeshellarg(PHP_BINARY) . ' ' . escapeshellarg($path), $testStatus);
    if ($testStatus !== 0) exit($testStatus);
}
echo "WIFI PHP CI: PASS (" . implode(', ', $names) . ")\n";
