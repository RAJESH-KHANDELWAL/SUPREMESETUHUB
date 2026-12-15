<?php
/** PHP tests for Backend Global Foundation Ecosystem. */
require_once dirname(__DIR__) . '/foundation/global_ecosystem/manager.php';
require_once dirname(__DIR__) . '/foundation/global_ecosystem/global_foundation_ecosystem/manager.php';

function assert_global_foundation_ecosystem(bool $condition, string $message): void {
    if (!$condition) {
        throw new RuntimeException($message);
    }
}

$globalManager = new BackendGlobalEcosystemManager();
$globalReport = $globalManager->health();
assert_global_foundation_ecosystem($globalReport['healthy'] === true, 'Backend Global Ecosystem health check failed');

$foundationManager = new BackendGlobalFoundationEcosystemManager();
$foundationReport = $foundationManager->health();
assert_global_foundation_ecosystem($foundationReport['healthy'] === true, 'Backend Global Foundation Ecosystem health check failed');
assert_global_foundation_ecosystem($foundationReport['name'] === 'BACKEND GLOBAL FOUNDATION ECOSYSTEM', 'Unexpected Global Foundation Ecosystem name');
assert_global_foundation_ecosystem($foundationReport['expected_domain_count'] === 12, 'Unexpected Foundation domain contract');
assert_global_foundation_ecosystem($foundationReport['present_domain_count'] === 12, 'Foundation domain structure is incomplete');
assert_global_foundation_ecosystem($foundationReport['implementation_status'] === 'STRUCTURE_SCAFFOLD_ONLY', 'Foundation implementation status must be explicit');
assert_global_foundation_ecosystem($foundationReport['provider_operations_enabled'] === false, 'Foundation must not claim provider operations are enabled');

echo "Backend Global Foundation Ecosystem PHP tests passed.\n";
