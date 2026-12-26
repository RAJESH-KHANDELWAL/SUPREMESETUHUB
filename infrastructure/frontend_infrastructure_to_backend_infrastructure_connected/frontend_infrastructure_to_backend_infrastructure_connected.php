<?php
/** frontend_infrastructure_to_backend_infrastructure_connected structural connection check; not a runtime bridge. */
$directory = __DIR__;
$root = null;
while ($directory !== dirname($directory)) {
    if (is_file($directory . '/foundation/manager.py') && is_file($directory . '/backend/foundation/manager.py')) {
        $root = $directory;
        break;
    }
    $directory = dirname($directory);
}
if ($root === null) {
    fwrite(STDERR, "Repository root was not found." . PHP_EOL);
    exit(1);
}
$checks = [
        'source_manager_python' => is_file($root . '/frontend/infrastructure/manager.py'),
        'source_manager_php' => is_file($root . '/frontend/infrastructure/manager.php'),
        'target_manager_python' => is_file($root . '/backend/infrastructure/manager.py'),
        'target_manager_php' => is_file($root . '/backend/infrastructure/manager.php'),
        'source_python_area' => is_dir($root . '/frontend/py'),
        'source_php_area' => is_dir($root . '/frontend/php'),
        'target_python_area' => is_dir($root . '/backend/py'),
        'target_php_area' => is_dir($root . '/backend/php'),
];
$healthy = !in_array(false, $checks, true);
$report = ['name' => 'FRONTEND_INFRASTRUCTURE_TO_BACKEND_INFRASTRUCTURE_CONNECTED', 'direction' => 'frontend_to_backend', 'checks' => $checks, 'connected' => $healthy, 'connection_type' => 'filesystem structure check; not a runtime bridge'];
echo json_encode($report, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES) . PHP_EOL;
exit($healthy ? 0 : 1);
