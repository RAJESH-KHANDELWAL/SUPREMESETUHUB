<?php
declare(strict_types=1);
/** Run PHP syntax and contract checks for the BACKEND GLOBAL DATABASE ECOSYSTEM. */
$root = __DIR__;
while (!is_file($root . '/backend/__init__.py')) {
    $parent = dirname($root);
    if ($parent === $root) {
        fwrite(STDERR, "Repository root not found.\n");
        exit(2);
    }
    $root = $parent;
}
$sources = [
    "backend/database/database.php",
];
foreach ($sources as $relative) {
    $file = $root . '/' . $relative;
    if (!is_file($file)) {
        fwrite(STDERR, "Required PHP source missing: {$relative}\n");
        exit(2);
    }
    passthru(escapeshellarg(PHP_BINARY) . ' -l ' . escapeshellarg($file), $status);
    if ($status !== 0) {
        exit($status);
    }
}
$test = $root . '/backend/test/global_ecosystem/global_test_ecosystem/test_backend_global_database_ecosystem/test_backend_global_database_ecosystem.php';
if (!is_file($test)) {
    fwrite(STDERR, "Required PHP test missing: {$test}\n");
    exit(2);
}
passthru(escapeshellarg(PHP_BINARY) . ' ' . escapeshellarg($test), $status);
if ($status !== 0) {
    exit($status);
}
echo "BACKEND GLOBAL DATABASE ECOSYSTEM PHP CI: PASS" . PHP_EOL;
