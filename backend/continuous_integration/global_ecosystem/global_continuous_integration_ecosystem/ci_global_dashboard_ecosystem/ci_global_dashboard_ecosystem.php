<?php
declare(strict_types=1);
/** Run the Global Dashboard Ecosystem PHP regression suite. */
$root = dirname(__DIR__, 5);
$test = $root . '/backend/test/global_ecosystem/global_test_ecosystem/test_dashboard_ecosystem/php/test_global_dashboard_ecosystem.php';
if (!is_file($test)) {
    fwrite(STDERR, "Required Global Dashboard Ecosystem PHP test is missing: {$test}\\n");
    exit(2);
}
 passthru(escapeshellarg(PHP_BINARY) . ' ' . escapeshellarg($test), $status);
exit($status);
