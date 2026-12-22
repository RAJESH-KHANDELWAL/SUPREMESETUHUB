<?php
declare(strict_types=1);
$root = __DIR__;
while (!is_file($root . '/backend/foundation/manager.py')) { $parent = dirname($root); if ($parent === $root) { fwrite(STDERR, "Repository root not found: backend/foundation/manager.py\\n"); exit(2); } $root = $parent; }
$test = $root . '/backend/test/global_ecosystem/global_test_ecosystem/php/global_ecosystem/global_php_ecosystem/php_backend_global_operating_system_ecosystem/test_backend_global_operating_system_ecosystem.php';
if (!is_file($test)) { fwrite(STDERR, "PHP Foundation test missing: {$test}\\n"); exit(2); }
passthru(escapeshellarg(PHP_BINARY) . ' ' . escapeshellarg($test), $status); exit($status);
