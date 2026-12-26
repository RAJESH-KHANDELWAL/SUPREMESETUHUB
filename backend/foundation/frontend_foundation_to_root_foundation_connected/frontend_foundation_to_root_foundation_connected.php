<?php
/** FRONTEND_TO_ROOT Foundation connection structural check. */
function frontend_foundation_to_root_foundation_connected(): array {
    $root = dirname(__DIR__, 3);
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
    return ['name'=>'FRONTEND_FOUNDATION_TO_ROOT_FOUNDATION_CONNECTED', 'direction'=>'frontend_to_root', 'checks'=>$checks, 'connected'=>!in_array(false,$checks,true)];
}
