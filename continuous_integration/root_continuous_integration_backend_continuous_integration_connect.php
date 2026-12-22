<?php
/** Root CI -> Backend CI connection (PHP). */
require_once dirname(__DIR__).'/backend/continuous_integration/ci_layer_connections.php';

function root_continuous_integration_backend_continuous_integration_connect(): array {
    $report = run_backend_layer_ci();
    return ['name'=>'ROOT_TO_BACKEND_CI','connected'=>(bool)($report['healthy'] ?? false),
        'target'=>'backend/continuous_integration/ci_layer_connections.php','report'=>$report];
}
