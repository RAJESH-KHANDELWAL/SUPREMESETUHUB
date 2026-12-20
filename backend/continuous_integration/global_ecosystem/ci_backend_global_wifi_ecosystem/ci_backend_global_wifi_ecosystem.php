<?php
declare(strict_types=1);

/** Backend Global WiFi CI entry point; delegates to the canonical WiFi CI runner. */
$root = dirname(__DIR__, 3);
$runner = $root
    . '/backend/continuous_integration/global_ecosystem'
    . '/global_continuous_integration_ecosystem/ci_wifi_ecosystem/ci_wifi_ecosystem.php';

$selected = $argv[1] ?? 'all';
$allowed = ['all', 'wifi', 'core', 'engine', 'config', 'provider'];
if (!in_array($selected, $allowed, true)) {
    fwrite(STDERR, "Usage: php ci_backend_global_wifi_ecosystem.php [all|wifi|core|engine|config|provider]\n");
    exit(2);
}
if (!is_file($runner)) {
    fwrite(STDERR, "Canonical WiFi PHP CI runner missing: {$runner}\n");
    exit(2);
}

passthru(escapeshellarg(PHP_BINARY) . ' ' . escapeshellarg($runner) . ' ' . escapeshellarg($selected), $status);
exit($status);
