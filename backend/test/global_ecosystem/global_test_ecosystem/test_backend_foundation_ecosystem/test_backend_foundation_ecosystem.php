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

/** BACKEND FOUNDATION regression test. */
$root = __DIR__;
while (!is_file($root . '/backend/infrastructure/manager.php')) { $parent = dirname($root); if ($parent === $root) { throw new RuntimeException('Repository root not found'); } $root = $parent; }
require_once $root . '/backend/foundation/manager.php';
$manager = new BackendFoundationManager();
$report = $manager->health();
if (($report['name'] ?? '') !== 'BACKEND FOUNDATION') { throw new RuntimeException('Unexpected manager name'); }
if (!is_array($report['checks'] ?? null)) { throw new RuntimeException('Health checks missing'); }
if (($report['healthy'] ?? false) !== true) { throw new RuntimeException('Foundation health check failed'); }
echo 'BACKEND FOUNDATION PHP tests passed.' . PHP_EOL;
