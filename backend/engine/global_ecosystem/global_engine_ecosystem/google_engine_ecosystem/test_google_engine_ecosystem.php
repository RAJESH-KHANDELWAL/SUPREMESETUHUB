<?php
declare(strict_types=1);

/** Offline integration smoke test for the GOOGLE ENGINE ECOSYSTEM PHP facade. */
require_once __DIR__ . '/manager.php';

function assertGoogleEngineTest(bool $condition, string $message): void
{
    if (!$condition) {
        fwrite(STDERR, "GOOGLE ENGINE PHP TEST FAIL: {$message}\n");
        exit(1);
    }
}

$status = GoogleEngineEcosystemManager::status();
assertGoogleEngineTest(($status['layer'] ?? null) === 'ENGINE', 'layer must be ENGINE');
assertGoogleEngineTest(($status['ecosystem'] ?? null) === 'GOOGLE ENGINE ECOSYSTEM', 'ecosystem identity mismatch');
assertGoogleEngineTest(($status['live_connection_verified'] ?? null) === false, 'offline boundary must remain explicit');

$inventory = GoogleEngineEcosystemManager::listChildEcosystems();
assertGoogleEngineTest(($inventory['count'] ?? -1) === count($inventory['children'] ?? []), 'inventory count mismatch');

$normalized = GoogleEngineEcosystemManager::normalizeOperation([
    'operation_id' => '  offline-smoke  ',
    'operation_type' => '  INSPECT  ',
]);
assertGoogleEngineTest($normalized['operation_id'] === 'offline-smoke', 'operation ID normalization failed');
assertGoogleEngineTest($normalized['operation_type'] === 'INSPECT', 'operation type normalization failed');
assertGoogleEngineTest($normalized['execution_enabled'] === false, 'execution must remain disabled');

echo "GOOGLE ENGINE PHP TEST: PASS\n";
