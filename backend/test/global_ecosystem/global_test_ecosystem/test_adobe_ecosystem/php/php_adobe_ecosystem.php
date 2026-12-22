<?php
declare(strict_types=1);

/** Run every implemented Adobe PHP test suite. */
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
    fwrite(STDERR, "ADOBE ECOSYSTEM PHP TESTS: no test files found.\n");
    exit(2);
}

$repositoryRoot = dirname(__DIR__, 5);
$apiTestRoot = $repositoryRoot . '/backend/api/global_ecosystem/global_api_ecosystem/adobe_api_ecosystem';
if (is_dir($apiTestRoot)) {
    $iterator = new RecursiveIteratorIterator(new RecursiveDirectoryIterator($apiTestRoot, FilesystemIterator::SKIP_DOTS));
    foreach ($iterator as $fileInfo) {
        if ($fileInfo->isFile() && $fileInfo->getFilename() === 'test_contract.php') {
            $testFiles[] = $fileInfo->getPathname();
        }
    }
    $testFiles = array_values(array_unique($testFiles));
    sort($testFiles, SORT_STRING);
}
$failures = 0;
foreach ($testFiles as $file) {
    fwrite(STDOUT, "Running " . basename(dirname($file)) . "/" . basename($file) . "\n");
    passthru(escapeshellarg(PHP_BINARY) . ' ' . escapeshellarg($file), $status);
    if ($status !== 0) $failures++;
}
fwrite(STDOUT, sprintf("Adobe PHP suites: %d; failures: %d\n", count($testFiles), $failures));
exit($failures === 0 ? 0 : 1);
