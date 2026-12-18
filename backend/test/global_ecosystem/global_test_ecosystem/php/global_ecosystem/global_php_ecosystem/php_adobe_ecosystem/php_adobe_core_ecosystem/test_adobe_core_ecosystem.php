<?php
declare(strict_types=1);
/** Adobe Core PHP regression test entry point in the canonical test tree. */
$root = dirname(__DIR__, 8);
$test = $root . '/backend/core/global_ecosystem/global_core_ecosystem/adobe_core_ecosystem/test_adobe_core_ecosystem.php';
if (!is_file($test)) {
    fwrite(STDERR, "ADOBE PHP TEST: source contract test is missing.\n");
    exit(2);
}
passthru(escapeshellarg(PHP_BINARY) . ' ' . escapeshellarg($test), $status);
exit($status);
