<?php
/** Root CI -> Backend CI connection (PHP). */
$backendCi = dirname(__DIR__, 2).'/backend/continuous_integration/continuous_integration.php';
if (!is_file($backendCi)) {
    function root_continuous_integration_backend_continuous_integration_connect(): array {
        return ['name'=>'ROOT_TO_BACKEND_CI','connected'=>false,'reason'=>'Backend CI entry point missing'];
    }
} else {
    require_once $backendCi;
    function root_continuous_integration_backend_continuous_integration_connect(): array {
        $report = run_backend_layer_ci();
        return ['name'=>'ROOT_TO_BACKEND_CI','connected'=>(bool)($report['healthy'] ?? false),
            'target'=>'backend/continuous_integration/continuous_integration.php','report'=>$report];
    }
}
