<?php
declare(strict_types=1);
/** Canonical Backend Foundation Ecosystem PHP CI runner. */
$root = null;
for ($candidate = __DIR__; ; $candidate = dirname($candidate)) {
    if (is_file($candidate . '/backend/foundation/manager.php')) { $root = $candidate; break; }
    if (dirname($candidate) === $candidate) break;
}
$test = 'backend/test/test_backend_foundation_ecosystem/php/test_backend_foundation_ecosystem.php';
if ($root === null || !is_file($root . '/' . $test)) {
    fwrite(STDERR, "Backend Foundation Ecosystem PHP CI: repository or test file missing\n");
    exit(2);
}
foreach ([$root . '/backend/foundation/manager.php', $root . '/' . $test] as $file) {
    passthru(escapeshellarg(PHP_BINARY) . ' -l ' . escapeshellarg($file), $status);
    if ($status !== 0) exit($status);
}
passthru(escapeshellarg(PHP_BINARY) . ' ' . escapeshellarg($root . '/' . $test), $status);
if ($status !== 0) exit($status);
echo "BACKEND FOUNDATION ECOSYSTEM PHP CI: PASS\n";
