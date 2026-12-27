<?php
declare(strict_types=1);
/** Run PHP syntax checks for the BACKEND GLOBAL DATABASE ECOSYSTEM. */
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
echo "BACKEND GLOBAL DATABASE ECOSYSTEM PHP CI: PASS (syntax checks only; dedicated PHP test was removed)." . PHP_EOL;
