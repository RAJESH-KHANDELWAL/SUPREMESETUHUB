<?php
/** Root CI -> Frontend CI connection (PHP). */
require_once dirname(__DIR__).'/frontend/continuous_integration/ci_layer_connections.php';

function root_continuous_integration_frontend_continuous_integration_connect(): array {
    $report = run_frontend_layer_ci();
    return ['name'=>'ROOT_TO_FRONTEND_CI','connected'=>(bool)($report['healthy'] ?? false),
        'target'=>'frontend/continuous_integration/ci_layer_connections.php','report'=>$report];
}
