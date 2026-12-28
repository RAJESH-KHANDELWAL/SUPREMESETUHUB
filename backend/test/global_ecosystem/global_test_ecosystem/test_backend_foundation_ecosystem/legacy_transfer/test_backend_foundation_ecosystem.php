<?php
declare(strict_types=1);
/** Canonical nested PHP test entry for Backend Foundation. */
$root = null;
for ($candidate = __DIR__; ; $candidate = dirname($candidate)) {
    if (is_file($candidate . '/backend/test/test_backend_foundation.php')) { $root = $candidate; break; }
    if (dirname($candidate) === $candidate) break;
}
if ($root === null) throw new RuntimeException('Repository root not found.');
$command = escapeshellarg(PHP_BINARY) . ' ' . escapeshellarg($root . '/backend/test/test_backend_foundation.php');
passthru($command, $status);
if ($status !== 0) exit($status);
echo "NESTED BACKEND FOUNDATION PHP TEST: PASS\n";
