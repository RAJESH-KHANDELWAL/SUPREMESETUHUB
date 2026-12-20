<?php
declare(strict_types=1);

/** Contract checks for the Backend Global WiFi CI entry points. */
$root = dirname(__DIR__, 6);
$base = $root . '/backend/continuous_integration/global_ecosystem/ci_backend_global_wifi_ecosystem';
$canonical = $root . '/backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_wifi_ecosystem';
$required = [
    $base . '/ci_backend_global_wifi_ecosystem.py',
    $base . '/ci_backend_global_wifi_ecosystem.php',
    $canonical . '/ci_wifi_ecosystem.py',
    $canonical . '/ci_wifi_ecosystem.php',
];
foreach ($required as $path) {
    if (!is_file($path)) {
        fwrite(STDERR, "BACKEND GLOBAL WIFI ECOSYSTEM TEST: missing {$path}\n");
        exit(1);
    }
}
echo "BACKEND GLOBAL WIFI ECOSYSTEM PHP TEST: PASS\n";
