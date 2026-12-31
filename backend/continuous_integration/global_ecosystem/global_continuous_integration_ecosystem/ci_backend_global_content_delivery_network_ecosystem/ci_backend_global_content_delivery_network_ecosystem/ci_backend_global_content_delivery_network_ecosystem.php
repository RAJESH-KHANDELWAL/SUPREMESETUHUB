<?php
declare(strict_types=1);
$root = __DIR__;
while (!is_file($root . '/backend/infrastructure/manager.php')) { $parent = dirname($root); if ($parent === $root) { fwrite(STDERR, "Repository root not found.\n"); exit(2); } $root = $parent; }
$test = $root . '/backend/test/global_ecosystem/global_test_ecosystem/test_backend_infrastructure_global_content_delivery_network_ecosystem/test_backend_infrastructure_global_content_delivery_network_ecosystem.php';
if (!is_file($test)) { fwrite(STDERR, "PHP test missing: {$test}\n"); exit(2); }
passthru(escapeshellarg(PHP_BINARY) . ' ' . escapeshellarg($test), $status); exit($status);
