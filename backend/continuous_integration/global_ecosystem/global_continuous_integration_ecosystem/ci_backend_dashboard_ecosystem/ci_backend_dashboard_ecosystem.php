<?php
declare(strict_types=1);
/** Run the Dashboard Ecosystem PHP regression suite. */
$root = dirname(__DIR__, 5);
$tests = [
    $root . '/backend/test/global_ecosystem/global_test_ecosystem/test_dashboard_ecosystem/php/test_dashboard_ecosystem.php',
    $root . '/backend/test/global_ecosystem/global_test_ecosystem/test_dashboard_ecosystem/php/test_global_dashboard_ecosystem.php',
];
foreach ($tests as $test) {
    if (!is_file($test)) {
        fwrite(STDERR, "Required Dashboard Ecosystem PHP test is missing: {$test}\n");
        exit(2);
    }
    passthru(escapeshellarg(PHP_BINARY) . ' ' . escapeshellarg($test), $status);
    if ($status !== 0) {
        exit($status);
    }
}
exit(0);
