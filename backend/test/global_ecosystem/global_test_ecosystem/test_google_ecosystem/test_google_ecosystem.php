<?php
declare(strict_types=1);

/** Run every implemented category-level Google PHP test. */
$categoryDirectories = glob(__DIR__ . '/test_google_*_ecosystem/php', GLOB_ONLYDIR) ?: [];
sort($categoryDirectories, SORT_STRING);
$testFiles = [];
foreach ($categoryDirectories as $directory) {
    foreach (glob($directory . '/test_google_*_ecosystem.php') ?: [] as $file) {
        $testFiles[] = $file;
    }
}
sort($testFiles, SORT_STRING);

if ($testFiles === []) {
    fwrite(STDERR, "No Google ecosystem PHP test files are currently available.\n");
    exit(1);
}

$failures = 0;
foreach ($testFiles as $file) {
    fwrite(STDOUT, "Running " . basename(dirname(dirname($file))) . "/php/" . basename($file) . "\n");
    $process = proc_open([PHP_BINARY, $file], [0 => STDIN, 1 => STDOUT, 2 => STDERR], $pipes, dirname(__DIR__, 5));
    if (!is_resource($process)) {
        fwrite(STDERR, "Could not start PHP test: {$file}\n");
        $failures++;
        continue;
    }
    if (proc_close($process) !== 0) {
        $failures++;
    }
}
fwrite(STDOUT, sprintf("Google PHP suites: %d; failures: %d\n", count($testFiles), $failures));
exit($failures === 0 ? 0 : 1);
