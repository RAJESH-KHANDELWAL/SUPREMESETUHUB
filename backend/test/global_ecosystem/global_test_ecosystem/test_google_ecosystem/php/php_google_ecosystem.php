<?php
declare(strict_types=1);

/** Run every central Google PHP test, including all 13 category suites. */
$root = dirname(__DIR__, 6);
$testRoot = __DIR__;
$files = glob($testRoot . '/test_google_*.php') ?: [];
foreach (glob($testRoot . '/php_google_*_ecosystem', GLOB_ONLYDIR) ?: [] as $directory) {
    foreach (glob($directory . '/test_google_*.php') ?: [] as $file) {
        $files[] = $file;
    }
}
sort($files, SORT_STRING);
if ($files === []) {
    fwrite(STDERR, "GOOGLE PHP TESTS: no test files found.\n");
    exit(2);
}
$failures = 0;
foreach ($files as $file) {
    fwrite(STDOUT, 'Running ' . basename(dirname($file)) . '/' . basename($file) . "\n");
    $process = proc_open([PHP_BINARY, $file], [0 => STDIN, 1 => STDOUT, 2 => STDERR], $pipes, $root);
    if (!is_resource($process) || proc_close($process) !== 0) {
        $failures++;
    }
}
fwrite(STDOUT, sprintf("Google PHP suites: %d; failures: %d\n", count($files), $failures));
exit($failures === 0 ? 0 : 1);
