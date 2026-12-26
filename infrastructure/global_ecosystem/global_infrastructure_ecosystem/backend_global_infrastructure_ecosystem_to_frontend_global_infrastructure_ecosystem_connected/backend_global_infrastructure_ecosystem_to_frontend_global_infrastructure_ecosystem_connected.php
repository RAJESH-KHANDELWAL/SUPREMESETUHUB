<?php
/** backend_global_infrastructure_ecosystem_to_frontend_global_infrastructure_ecosystem_connected structural connection check; not a runtime bridge. */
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
        'source_ecosystem' => is_dir($root . '/backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem'),
        'target_ecosystem' => is_dir($root . '/frontend/infrastructure/global_ecosystem/global_infrastructure_ecosystem'),
        'source_manager_python' => is_file($root . '/backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.py'),
        'source_manager_php' => is_file($root . '/backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.php'),
];
$healthy = !in_array(false, $checks, true);
$report = ['name' => 'BACKEND_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_TO_FRONTEND_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_CONNECTED', 'direction' => 'backend_to_frontend', 'checks' => $checks, 'connected' => $healthy, 'connection_type' => 'filesystem structure check; not a runtime bridge'];
echo json_encode($report, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES) . PHP_EOL;
exit($healthy ? 0 : 1);
