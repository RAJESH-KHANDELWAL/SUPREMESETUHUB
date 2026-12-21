<?php
declare(strict_types=1);

/** Run all implemented Adobe ecosystem PHP category suites. */
$categoryDirectories = glob(__DIR__ . '/php_adobe_*_ecosystem', GLOB_ONLYDIR) ?: [];
sort($categoryDirectories, SORT_STRING);
$testFiles = [];
foreach ($categoryDirectories as $directory) {
    foreach (glob($directory . '/test_adobe_*.php') ?: [] as $file) {
        $testFiles[] = $file;
    }
}
sort($testFiles, SORT_STRING);

if ($testFiles === []) {
    fwrite(STDERR, "No Adobe ecosystem PHP test files are currently available.\n");
    exit(1);
}

$repositoryRoot = dirname(__DIR__, 7);
$failures = 0;
foreach ($testFiles as $file) {
    fwrite(STDOUT, "Running " . basename(dirname($file)) . "/" . basename($file) . "\n");
    $process = proc_open([PHP_BINARY, $file], [0 => STDIN, 1 => STDOUT, 2 => STDERR], $pipes, $repositoryRoot);
    if (!is_resource($process)) {
        fwrite(STDERR, "Could not start PHP test: {$file}\n");
        $failures++;
        continue;
    }
    if (proc_close($process) !== 0) {
        $failures++;
    }
}
fwrite(STDOUT, sprintf("Adobe PHP suites: %d; failures: %d\n", count($testFiles), $failures));
exit($failures === 0 ? 0 : 1);
