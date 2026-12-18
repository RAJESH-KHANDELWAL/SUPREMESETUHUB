<?php
declare(strict_types=1);
$root = null;
for ($candidate = __DIR__; ; $candidate = dirname($candidate)) {
    if (is_file($candidate . '/backend/foundation/manager.php')) { $root = $candidate; break; }
    if (dirname($candidate) === $candidate) break;
}
$test = 'backend/test/global_ecosystem/global_test_ecosystem/php/global_ecosystem/global_php_ecosystem/php_backend_global_foundation_ecosystem/test_backend_global_foundation_ecosystem.php';
if ($root === null || !is_file($root . '/' . $test)) { fwrite(STDERR, "Global Foundation PHP CI: required file missing\n"); exit(2); }
foreach ([$root . '/backend/foundation/global_ecosystem/global_foundation_ecosystem/manager.php', $root . '/' . $test] as $file) {
    passthru(escapeshellarg(PHP_BINARY) . ' -l ' . escapeshellarg($file), $status);
    if ($status !== 0) exit($status);
}
passthru(escapeshellarg(PHP_BINARY) . ' ' . escapeshellarg($root . '/' . $test), $status);
if ($status !== 0) exit($status);
echo "BACKEND GLOBAL FOUNDATION PHP CI: PASS\n";
