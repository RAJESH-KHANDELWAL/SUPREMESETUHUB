<?php
declare(strict_types=1);

$repoRoot = dirname(__DIR__, 7);
require_once $repoRoot . '/backend/engine/global_ecosystem/global_engine_ecosystem/google_engine_ecosystem/manager.php';

if (!class_exists('GoogleEngineEcosystemManager')) {
    throw new RuntimeException('Google Engine PHP manager was not loaded.');
}
$status = GoogleEngineEcosystemManager::status();
if (($status['provider'] ?? null) !== 'Google' || ($status['layer'] ?? null) !== 'ENGINE') {
    throw new RuntimeException('Google Engine manager identity mismatch.');
}
if (($status['live_connection_verified'] ?? null) !== false || ($status['workloads_executed'] ?? null) !== 0) {
    throw new RuntimeException('Google Engine must not claim live execution.');
}
$children = GoogleEngineEcosystemManager::listChildEcosystems();
if (($children['count'] ?? 0) < 1 || $children['count'] !== count($children['children'] ?? [])) {
    throw new RuntimeException('Google Engine child catalog is empty or inconsistent.');
}
$operation = GoogleEngineEcosystemManager::normalizeOperation([
    'operation_id' => 'contract-check',
    'operation_type' => 'PLAN',
]);
if (($operation['execution_enabled'] ?? null) !== false) {
    throw new RuntimeException('Engine operation contract must remain non-executing.');
}
echo "GOOGLE ENGINE PHP TESTS: PASS\\n";
