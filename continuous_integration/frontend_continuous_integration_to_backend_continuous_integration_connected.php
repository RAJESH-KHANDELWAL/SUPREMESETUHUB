<?php
/** Frontend CI -> Backend CI CI connection (PHP structural handshake). */
function frontend_continuous_integration_backend_continuous_integration_connect(): array {
    $root = dirname(__DIR__);
    $required = [
        'target_ci_python' => $root.'/backend/continuous_integration/ci_layer_connections.py',
        'target_ci_php' => $root.'/backend/continuous_integration/ci_layer_connections.php',
        'frontend_ci_python' => $root.'/frontend/continuous_integration/ci_layer_connections.py',
        'frontend_ci_php' => $root.'/frontend/continuous_integration/ci_layer_connections.php',
    ];
    $checks = [];
    foreach ($required as $key=>$path) { $checks[$key] = is_file($path); }
    return ['name'=>'frontend_continuous_integration_backend_continuous_integration_connect','connected'=>!in_array(false,$checks,true),'checks'=>$checks];
}
