<?php
declare(strict_types=1);
/** Discover and run implemented Adobe ecosystem PHP test suites. */
$directories = glob(__DIR__ . '/php_adobe_*_ecosystem', GLOB_ONLYDIR) ?: [];
sort($directories, SORT_STRING);
$tests = [];
foreach ($directories as $directory) {
    foreach (glob($directory . '/test_adobe_*.php') ?: [] as $file) {
        $tests[] = $file;
    }
}
sort($tests, SORT_STRING);
if ($tests === []) {
    fwrite(STDERR, "ADOBE PHP TESTS: no test files found.\n");
    exit(2);
}
$root = dirname(__DIR__, 8);
$failures = 0;
foreach ($tests as $file) {
    fwrite(STDOUT, "Running " . basename(dirname($file)) . "/" . basename($file) . "\n");
    passthru(escapeshellarg(PHP_BINARY) . ' ' . escapeshellarg($file), $status);
    if ($status !== 0) $failures++;
}
fwrite(STDOUT, sprintf("Adobe PHP suites: %d; failures: %d\n", count($tests), $failures));
exit($failures === 0 ? 0 : 1);
