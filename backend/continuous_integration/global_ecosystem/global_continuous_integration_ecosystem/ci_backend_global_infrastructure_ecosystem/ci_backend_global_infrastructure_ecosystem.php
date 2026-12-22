<?php
/** BACKEND GLOBAL INFRASTRUCTURE ECOSYSTEM PHP CI entry point. */
$root = __DIR__;
while (!is_file($root . '/backend/infrastructure/manager.php')) { $parent = dirname($root); if ($parent === $root) { fwrite(STDERR, "Repository root not found.\n"); exit(2); } $root = $parent; }
$test = $root . '/backend/test/global_ecosystem/global_test_ecosystem/php/global_ecosystem/global_php_ecosystem/php_backend_global_infrastructure/test_backend_global_infrastructure_ecosystem.php';
if (!is_file($test)) { fwrite(STDERR, "PHP test file missing: " . $test . PHP_EOL); exit(2); }
passthru(escapeshellarg(PHP_BINARY) . ' ' . escapeshellarg($test), $status);
echo 'BACKEND GLOBAL INFRASTRUCTURE ECOSYSTEM PHP CI: ' . ($status === 0 ? 'PASS' : 'FAIL') . PHP_EOL;
exit($status);
