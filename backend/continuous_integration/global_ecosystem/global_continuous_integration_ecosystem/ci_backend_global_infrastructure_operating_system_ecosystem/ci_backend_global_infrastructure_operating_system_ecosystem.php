<?php
declare(strict_types=1);
/** PHP CI entry point for the Backend Global Infrastructure Operating System Ecosystem. */
$root = __DIR__;
while (!is_file($root . '/backend/infrastructure/manager.php')) {
    $parent = dirname($root);
    if ($parent === $root) { fwrite(STDERR, "Repository root not found.\n"); exit(2); }
    $root = $parent;
}
$test = $root . '/backend/test/global_ecosystem/global_test_ecosystem/php/global_ecosystem/global_php_ecosystem/php_backend_global_infrastructure_operating_system_ecosystem/test_backend_global_infrastructure_operating_system_ecosystem.php';
if (!is_file($test)) { fwrite(STDERR, "PHP Infrastructure Operating System test missing: {$test}\n"); exit(2); }
passthru(escapeshellarg(PHP_BINARY) . ' ' . escapeshellarg($test), $status);
exit($status);
