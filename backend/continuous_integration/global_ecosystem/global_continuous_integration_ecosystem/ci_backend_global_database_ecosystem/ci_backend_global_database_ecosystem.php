<?php
declare(strict_types=1);
$slug = basename(__DIR__); $component = substr($slug, strlen('ci_backend_global_'), -strlen('_ecosystem'));
$root = __DIR__;
while (!is_file($root . '/backend/infrastructure/manager.php')) { $parent = dirname($root); if ($parent === $root) { fwrite(STDERR, "Repository root not found.\n"); exit(2); } $root = $parent; }
$test = $root . '/backend/test/global_ecosystem/global_test_ecosystem/php/global_ecosystem/global_php_ecosystem/php_backend_global_' . $component . '_ecosystem/test_backend_global_' . $component . '_ecosystem.php';
if (!is_file($test)) { fwrite(STDERR, "PHP test missing: {$test}\n"); exit(2); }
passthru(escapeshellarg(PHP_BINARY) . ' ' . escapeshellarg($test), $status); exit($status);
