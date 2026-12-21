<?php
declare(strict_types=1);

/** Adobe PHP CI: lint Core PHP files and run every central Adobe PHP test suite. */
$root = dirname(__DIR__, 7);
$base = $root . '/backend';
$core = $base . '/core/global_ecosystem/global_core_ecosystem/adobe_core_ecosystem';
$testRunner = $base . '/test/global_ecosystem/global_test_ecosystem/test_adobe_ecosystem/php/php_adobe_ecosystem.php';
foreach ([$core, $testRunner] as $required) {
    if (!is_dir($required) && !is_file($required)) {
        fwrite(STDERR, "ADOBE ECOSYSTEM CI: required path missing: {$required}\n");
        exit(2);
    }
}
$iterator = new RecursiveIteratorIterator(new RecursiveDirectoryIterator($core));
foreach ($iterator as $file) {
    if ($file->isFile() && strtolower($file->getExtension()) === 'php') {
        passthru(escapeshellarg(PHP_BINARY) . ' -l ' . escapeshellarg($file->getPathname()), $status);
        if ($status !== 0) exit($status);
    }
}
passthru(escapeshellarg(PHP_BINARY) . ' ' . escapeshellarg($testRunner), $status);
if ($status !== 0) exit($status);
echo "ADOBE ECOSYSTEM PHP CI: PASS\n";
