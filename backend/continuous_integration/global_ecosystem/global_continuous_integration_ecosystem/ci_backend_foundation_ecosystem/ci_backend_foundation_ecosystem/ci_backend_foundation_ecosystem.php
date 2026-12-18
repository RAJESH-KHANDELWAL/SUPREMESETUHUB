<?php
declare(strict_types=1);
/** Run Backend Foundation Ecosystem PHP syntax and contract tests. */
$root = dirname(__DIR__, 6);
$test = $root . '/backend/test/test_backend_foundation_ecosystem/php/test_backend_foundation_ecosystem.php';
$manager = $root . '/backend/foundation/manager.php';
if (!is_file($manager) || !is_file($test)) {
    fwrite(STDERR, "BACKEND FOUNDATION ECOSYSTEM PHP CI: required manager or test file missing\n");
    exit(2);
}
foreach ([$manager, $test] as $file) {
    passthru(escapeshellarg(PHP_BINARY) . ' -l ' . escapeshellarg($file), $status);
    if ($status !== 0) exit($status);
}
passthru(escapeshellarg(PHP_BINARY) . ' ' . escapeshellarg($test), $status);
if ($status !== 0) exit($status);
echo "BACKEND FOUNDATION ECOSYSTEM PHP CI: PASS\n";
