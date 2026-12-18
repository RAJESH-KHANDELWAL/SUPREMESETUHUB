<?php
declare(strict_types=1);

/** Run the complete offline Adobe Core PHP regression suite. */
$root = dirname(__DIR__, 6);
$tests = [
    $root . '/backend/test/global_ecosystem/global_test_ecosystem/test_adobe_ecosystem/php/php_adobe_core_ecosystem/test_adobe_core_ecosystem.php',
    $root . '/backend/core/global_ecosystem/global_core_ecosystem/adobe_core_ecosystem/test_adobe_core_ecosystem.php',
    $root . '/backend/core/global_ecosystem/global_core_ecosystem/adobe_core_ecosystem/tests/test_unmapped_product_managers.php',
];

foreach ($tests as $test) {
    if (!is_file($test)) {
        fwrite(STDERR, "Adobe Core CI ERROR: missing PHP test: {$test}\n");
        exit(2);
    }
    passthru(escapeshellarg(PHP_BINARY) . ' ' . escapeshellarg($test), $status);
    if ($status !== 0) {
        fwrite(STDERR, "Adobe Core CI FAILED: {$test}\n");
        exit($status);
    }
}

fwrite(STDOUT, "ADOBE CORE PHP CI RESULT: PASS (" . count($tests) . " suites)\n");
exit(0);
