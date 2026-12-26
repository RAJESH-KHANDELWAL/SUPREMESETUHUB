<?php
/** backend_infrastructure_to_frontend_infrastructure_connected structural connection check; not a runtime bridge. */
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
        'source_manager_python' => is_file($root . '/backend/infrastructure/manager.py'),
        'source_manager_php' => is_file($root . '/backend/infrastructure/manager.php'),
        'target_manager_python' => is_file($root . '/frontend/infrastructure/manager.py'),
        'target_manager_php' => is_file($root . '/frontend/infrastructure/manager.php'),
        'source_python_area' => is_dir($root . '/backend/py'),
        'source_php_area' => is_dir($root . '/backend/php'),
        'target_python_area' => is_dir($root . '/frontend/py'),
        'target_php_area' => is_dir($root . '/frontend/php'),
];
$healthy = !in_array(false, $checks, true);
$report = ['name' => 'BACKEND_INFRASTRUCTURE_TO_FRONTEND_INFRASTRUCTURE_CONNECTED', 'direction' => 'backend_to_frontend', 'checks' => $checks, 'connected' => $healthy, 'connection_type' => 'filesystem structure check; not a runtime bridge'];
echo json_encode($report, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES) . PHP_EOL;
exit($healthy ? 0 : 1);
