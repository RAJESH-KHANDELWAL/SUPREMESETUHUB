<?php
/** CI_BACKEND_INFRASTRUCTURE_TO_ROOT_INFRASTRUCTURE_CONNECTED structural connection check. */
$directory = __DIR__;
$root = null;
while ($directory !== dirname($directory)) {
    if (is_file($directory.'/infrastructure/manager.py') && is_file($directory.'/backend/infrastructure/manager.py')) {
        $root = $directory;
        break;
    }
    $directory = dirname($directory);
}
if ($root === null) {
    fwrite(STDERR, "Repository root containing Root and Backend Infrastructure managers was not found.".PHP_EOL);
    exit(1);
}
$checks = [
    'root_infrastructure' => is_dir($root.'/infrastructure'),
    'backend_infrastructure' => is_dir($root.'/backend/infrastructure'),
    'root_infrastructure_manager_py' => is_file($root.'/infrastructure/manager.py'),
    'root_infrastructure_manager_php' => is_file($root.'/infrastructure/manager.php'),
    'backend_infrastructure_manager_py' => is_file($root.'/backend/infrastructure/manager.py'),
    'backend_infrastructure_manager_php' => is_file($root.'/backend/infrastructure/manager.php'),
    'backend_global_ci_area' => is_dir($root.'/backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem'),
];
$healthy = !in_array(false, $checks, true);
$report = [
    'name' => 'CI_BACKEND_INFRASTRUCTURE_TO_ROOT_INFRASTRUCTURE_CONNECTED',
    'direction' => 'backend_to_root',
    'area' => 'backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem',
    'checks' => $checks,
    'connected' => $healthy,
];
echo json_encode($report, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES).PHP_EOL;
exit($healthy ? 0 : 1);
