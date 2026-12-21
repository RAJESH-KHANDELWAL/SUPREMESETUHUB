<?php
declare(strict_types=1);

/** Adobe Ecosystem PHP CI: lint the implemented API package and run central PHP contracts. */
$root = dirname(__DIR__, 7);
$apiRoot = $root . '/backend/api/global_ecosystem/global_api_ecosystem/adobe_api_ecosystem';
$testRunner = $root . '/backend/test/global_ecosystem/global_test_ecosystem/test_adobe_ecosystem/php/php_adobe_ecosystem.php';

foreach ([$apiRoot, $testRunner] as $required) {
    if (!is_dir($required) && !is_file($required)) {
        fwrite(STDERR, "ADOBE ECOSYSTEM CI: required path missing: {$required}\n");
        exit(2);
    }
}

$iterator = new RecursiveIteratorIterator(
    new RecursiveDirectoryIterator($apiRoot, FilesystemIterator::SKIP_DOTS)
);
$phpFiles = [];
foreach ($iterator as $file) {
    if ($file->isFile() && strtolower($file->getExtension()) === 'php') {
        $phpFiles[] = $file->getPathname();
    }
}
sort($phpFiles, SORT_STRING);

foreach ($phpFiles as $file) {
    passthru(escapeshellarg(PHP_BINARY) . ' -l ' . escapeshellarg($file), $status);
    if ($status !== 0) {
        exit($status);
    }
}

passthru(escapeshellarg(PHP_BINARY) . ' ' . escapeshellarg($testRunner), $status);
if ($status !== 0) {
    exit($status);
}

echo sprintf("ADOBE ECOSYSTEM PHP CI: PASS (%d API PHP files linted)\n", count($phpFiles));
