<?php
/** Backend CI -> Frontend CI CI connection (PHP structural handshake). */
function backend_continuous_integration_frontend_continuous_integration_connect(): array {
    $root = dirname(__DIR__);
    $required = [
        'target_ci_python' => $root.'/frontend/continuous_integration/ci_layer_connections.py',
        'target_ci_php' => $root.'/frontend/continuous_integration/ci_layer_connections.php',
        'backend_ci_python' => $root.'/backend/continuous_integration/ci_layer_connections.py',
        'backend_ci_php' => $root.'/backend/continuous_integration/ci_layer_connections.php',
    ];
    $checks = [];
    foreach ($required as $key=>$path) { $checks[$key] = is_file($path); }
    return ['name'=>'backend_continuous_integration_frontend_continuous_integration_connect','connected'=>!in_array(false,$checks,true),'checks'=>$checks];
}
