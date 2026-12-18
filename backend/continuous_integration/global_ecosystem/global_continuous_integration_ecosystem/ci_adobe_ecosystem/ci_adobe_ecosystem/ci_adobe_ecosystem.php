<?php
declare(strict_types=1);
/** Adobe PHP CI: lint provider PHP files and run canonical Adobe PHP tests. */
$root = dirname(__DIR__, 6);
$base = $root . '/backend';
$core = $base . '/core/global_ecosystem/global_core_ecosystem/adobe_core_ecosystem';
$testRunner = $base . '/test/global_ecosystem/global_test_ecosystem/php/global_ecosystem/global_php_ecosystem/php_adobe_ecosystem/php_adobe_ecosystem.php';
foreach ([$core, $testRunner] as $required) {
    if (!is_dir($required) && !is_file($required)) {
        fwrite(STDERR, "ADOBE ECOSYSTEM CI: required PHP test path missing: {$required}\n");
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
passthru(escapeshellarg(PHP_BINARY) . ' ' . escapeshellarg($testRunner) . ' all', $status);
if ($status !== 0) exit($status);
echo "ADOBE ECOSYSTEM PHP CI: PASS\n";
