<?php
declare(strict_types=1);
$root = __DIR__;
while (!is_file($root . '/backend/infrastructure/manager.php')) {
    $parent = dirname($root);
    if ($parent === $root) { fwrite(STDERR, "Repository root not found.\n"); exit(2); }
    $root = $parent;
}
$test = $root . '/backend/test/global_test_ecosystem/global_php_ecosystem/ios_manager_test.php';
if (!is_file($test)) { fwrite(STDERR, "Global iOS PHP test missing: {$test}\n"); exit(2); }
passthru(escapeshellarg(PHP_BINARY) . ' ' . escapeshellarg($test), $status);
exit($status);
