<?php
/**
 * Repository-level CI orchestrator for all six directional layer links.
 * Each connector has a same-named directory containing its .py and .php files.
 * Reverse and peer links use non-recursive structural handshakes.
 */
require_once __DIR__.'/root_continuous_integration_to_backend_continuous_integration_connected/root_continuous_integration_to_backend_continuous_integration_connected.php';
require_once __DIR__.'/backend_continuous_integration_to_root_continuous_integration_connected/backend_continuous_integration_to_root_continuous_integration_connected.php';
require_once __DIR__.'/root_continuous_integration_to_frontend_continuous_integration_connected/root_continuous_integration_to_frontend_continuous_integration_connected.php';
require_once __DIR__.'/frontend_continuous_integration_to_root_continuous_integration_connected/frontend_continuous_integration_to_root_continuous_integration_connected.php';
require_once __DIR__.'/backend_continuous_integration_to_frontend_continuous_integration_connected/backend_continuous_integration_to_frontend_continuous_integration_connected.php';
require_once __DIR__.'/frontend_continuous_integration_to_backend_continuous_integration_connected/frontend_continuous_integration_to_backend_continuous_integration_connected.php';

function run_repository_ci_connections(): array {
    $reports = [
        'root_to_backend' => root_continuous_integration_backend_continuous_integration_connect(),
        'backend_to_root' => backend_continuous_integration_root_continuous_integration_connect(),
        'root_to_frontend' => root_continuous_integration_frontend_continuous_integration_connect(),
        'frontend_to_root' => frontend_continuous_integration_root_continuous_integration_connect(),
        'backend_to_frontend' => backend_continuous_integration_frontend_continuous_integration_connect(),
        'frontend_to_backend' => frontend_continuous_integration_backend_continuous_integration_connect(),
    ];
    $checks = [];
    foreach ($reports as $name => $report) {
        $checks[$name] = (bool)($report['connected'] ?? false);
    }
    $healthy = !in_array(false, $checks, true);
    return [
        'name' => 'REPOSITORY CONTINUOUS INTEGRATION CONNECTIONS',
        'status' => $healthy ? 'PASS' : 'FAIL',
        'checks' => $checks,
        'reports' => $reports,
        'healthy' => $healthy,
    ];
}

if (basename(__FILE__) === basename($_SERVER['SCRIPT_FILENAME'] ?? '')) {
    $report = run_repository_ci_connections();
    echo json_encode($report, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES).PHP_EOL;
    exit($report['healthy'] ? 0 : 1);
}
