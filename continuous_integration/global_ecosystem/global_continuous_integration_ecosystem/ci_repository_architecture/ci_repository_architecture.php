<?php
/** Canonical three-layer PHP CI entry point for the repository. */
$root = dirname(__DIR__, 4);
require_once $root.'/foundation/manager.php';
require_once $root.'/infrastructure/manager.php';
require_once $root.'/backend/continuous_integration/ci_layer_connections.php';
require_once $root.'/frontend/continuous_integration/ci_layer_connections.php';

function run_repository_architecture_ci(): array {
    $reports = [
        'repository_foundation' => (new RepositoryFoundationManager())->health(),
        'repository_infrastructure' => (new RepositoryInfrastructureManager())->health(),
        'backend_ci' => run_backend_layer_ci(),
        'frontend_ci' => run_frontend_layer_ci(),
    ];
    $checks = [];
    foreach ($reports as $name => $report) {
        $checks[$name] = (bool)($report['healthy'] ?? false);
    }
    $healthy = !in_array(false, $checks, true);
    return [
        'name' => 'THREE-LAYER REPOSITORY ARCHITECTURE PHP CI',
        'scope' => ['repository', 'backend', 'frontend'],
        'status' => $healthy ? 'PASS' : 'FAIL',
        'checks' => $checks, 'reports' => $reports,
        'healthy' => $healthy, 'provider_operations_enabled' => false,
    ];
}

if (basename(__FILE__) === basename($_SERVER['SCRIPT_FILENAME'] ?? '')) {
    $report = run_repository_architecture_ci();
    echo json_encode($report, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES).PHP_EOL;
    exit($report['healthy'] ? 0 : 1);
}
