<?php
declare(strict_types=1);

/** Run all Adobe API PHP syntax checks, family contract tests and the central API test. */
$root = dirname(__DIR__, 6);
$apiRoot = $root . '/backend/api/global_ecosystem/global_api_ecosystem/adobe_api_ecosystem';
$centralTest = $root . '/backend/test/global_ecosystem/global_test_ecosystem/test_adobe_ecosystem/php/php_adobe_api_ecosystem/test_adobe_api_ecosystem.php';

if (!is_dir($apiRoot) || !is_file($centralTest)) {
    fwrite(STDERR, "Missing Adobe API package or central PHP test entry point.\n");
    exit(2);
}

$iterator = new RecursiveIteratorIterator(
    new RecursiveDirectoryIterator($apiRoot, FilesystemIterator::SKIP_DOTS)
);
$phpFiles = [];
$testFiles = [];
foreach ($iterator as $fileInfo) {
    if (!$fileInfo->isFile() || strtolower($fileInfo->getExtension()) !== 'php') {
        continue;
    }
    $file = $fileInfo->getPathname();
    $phpFiles[] = $file;
    if (str_starts_with($fileInfo->getFilename(), 'test_')) {
        $testFiles[] = $file;
    }
}
sort($phpFiles, SORT_STRING);
sort($testFiles, SORT_STRING);

$failures = 0;
foreach ($phpFiles as $file) {
    passthru(escapeshellarg(PHP_BINARY) . ' -l ' . escapeshellarg($file), $status);
    if ($status !== 0) {
        $failures++;
    }
}

$testFiles[] = $centralTest;
$testFiles = array_values(array_unique($testFiles));
foreach ($testFiles as $file) {
    fwrite(STDOUT, "Running Adobe API PHP test: " . $file . "\n");
    passthru(escapeshellarg(PHP_BINARY) . ' ' . escapeshellarg($file), $status);
    if ($status !== 0) {
        $failures++;
    }
}

fwrite(STDOUT, sprintf(
    "ADOBE API PHP CI: %d PHP files linted; %d test suites; %d failures.\n",
    count($phpFiles),
    count($testFiles),
    $failures
));
exit($failures === 0 ? 0 : 1);
