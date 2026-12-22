<?php
/** Frontend CI -> Root CI connection (PHP), without recursive CI invocation. */
function frontend_continuous_integration_root_continuous_integration_connect(): array {
    $root = dirname(__DIR__);
    $required = [
        'root_ci_python' => $root.'/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_repository_architecture/ci_repository_architecture.py',
        'root_ci_php' => $root.'/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_repository_architecture/ci_repository_architecture.php',
        'root_foundation_python' => $root.'/foundation/manager.py',
        'root_foundation_php' => $root.'/foundation/manager.php',
        'root_infrastructure_python' => $root.'/infrastructure/manager.py',
        'root_infrastructure_php' => $root.'/infrastructure/manager.php',
    ];
    $checks = [];
    foreach ($required as $name=>$path) { $checks[$name] = is_file($path); }
    return ['name'=>'FRONTEND_TO_ROOT_CI','connected'=>!in_array(false,$checks,true),'checks'=>$checks];
}
