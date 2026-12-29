<?php
declare(strict_types=1);
/** Run BACKEND DATABASE GLOBAL ENGINE ECOSYSTEM PHP syntax and contract checks. */
$root = __DIR__;
while (!is_file($root . '/backend/__init__.py')) {
    $parent = dirname($root);
    if ($parent === $root) { fwrite(STDERR, "Repository root not found.\n"); exit(2); }
    $root = $parent;
}
$sources = [
    "backend/database/database.php"
];
$tests = [
    "backend/test/global_ecosystem/global_test_ecosystem/test_backend_database_global_engine_ecosystem/test_backend_database_global_engine_ecosystem.php",
];
$checked = 0;
foreach ($sources as $relative) {
    $file = $root . '/' . $relative;
    if (!is_file($file)) { fwrite(STDERR, "Required PHP source missing: {$relative}\n"); exit(2); }
    passthru(escapeshellarg(PHP_BINARY) . ' -l ' . escapeshellarg($file), $status);
    if ($status !== 0) exit($status);
    $checked++;
}
foreach ($tests as $relative) {
    $file = $root . '/' . $relative;
    if (!is_file($file)) { fwrite(STDERR, "Required PHP test missing: {$relative}\n"); exit(2); }
    passthru(escapeshellarg(PHP_BINARY) . ' ' . escapeshellarg($file), $status);
    if ($status !== 0) exit($status);
    $checked++;
}
if ($checked === 0) {
    echo "BACKEND DATABASE GLOBAL ENGINE ECOSYSTEM PHP CI: NO PHP CONTRACT TARGET CONFIGURED (Python CI is authoritative here)." . PHP_EOL;
} else {
    echo "BACKEND DATABASE GLOBAL ENGINE ECOSYSTEM PHP CI: PASS" . PHP_EOL;
}
