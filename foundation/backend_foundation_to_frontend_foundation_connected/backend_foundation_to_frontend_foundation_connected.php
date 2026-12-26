<?php
/** BACKEND_TO_FRONTEND Foundation connection structural check. */
function backend_foundation_to_frontend_foundation_connected(): array {
    $root = dirname(__DIR__, 2);
    $checks = [
        'root_foundation_manager_python' => is_file($root.'/foundation/manager.py'),
        'root_foundation_manager_php' => is_file($root.'/foundation/manager.php'),
        'backend_foundation_manager_python' => is_file($root.'/backend/foundation/manager.py'),
        'backend_foundation_manager_php' => is_file($root.'/backend/foundation/manager.php'),
        'frontend_foundation_manager_python' => is_file($root.'/frontend/foundation/manager.py'),
        'frontend_foundation_manager_php' => is_file($root.'/frontend/foundation/manager.php'),
        'root_python_category' => is_dir($root.'/py'),
        'root_php_category' => is_dir($root.'/php'),
        'backend_python_category' => is_dir($root.'/backend/py'),
        'backend_php_category' => is_dir($root.'/backend/php'),
        'frontend_python_category' => is_dir($root.'/frontend/py'),
        'frontend_php_category' => is_dir($root.'/frontend/php'),
    ];
    return ['name'=>'BACKEND_FOUNDATION_TO_FRONTEND_FOUNDATION_CONNECTED', 'direction'=>'backend_to_frontend', 'checks'=>$checks, 'connected'=>!in_array(false,$checks,true)];
}
