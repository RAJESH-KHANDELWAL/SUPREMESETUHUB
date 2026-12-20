<?php
declare(strict_types=1);

/** Structural contract check for Backend WiFi CI. */
$root = dirname(__DIR__, 5);
$base = $root . '/backend/continuous_integration/global_ecosystem/ci_backend_wifi_ecosystem';
$canonical = $root . '/backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_wifi_ecosystem';
$required = [
    $base . '/README.md',
    $base . '/ci_backend_wifi_ecosystem.py',
    $base . '/ci_backend_wifi_ecosystem.php',
    $base . '/workflow/workflow_backend_wifi_ecosystem.yml',
    $base . '/test/py/test_backend_wifi_ecosystem.py',
    $base . '/test/php/test_backend_wifi_ecosystem.php',
    $canonical . '/ci_wifi_ecosystem.py',
    $canonical . '/ci_wifi_ecosystem.php',
];
$missing = array_values(array_filter($required, static fn(string $path): bool => !is_file($path)));
if ($missing !== []) {
    fwrite(STDERR, "Missing Backend WiFi CI contract files:\n" . implode("\n", $missing) . "\n");
    exit(1);
}
echo "Backend WiFi CI contract: PASS\n";
