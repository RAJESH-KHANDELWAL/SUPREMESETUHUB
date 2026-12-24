<?php
/** CI_ROOT_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_TO_BACKEND_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_CONNECTED structural connection check. */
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
    'root_global_infrastructure_ecosystem' => is_dir($root.'/infrastructure/global_ecosystem/global_infrastructure_ecosystem'),
    'backend_global_infrastructure_ecosystem' => is_dir($root.'/backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem'),
    'root_global_infrastructure_manager_py' => is_file($root.'/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.py'),
    'root_global_infrastructure_manager_php' => is_file($root.'/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.php'),
    'backend_global_infrastructure_manager_py' => is_file($root.'/backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.py'),
    'backend_global_infrastructure_manager_php' => is_file($root.'/backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.php'),
    'backend_global_ci_area' => is_dir($root.'/backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem'),
];
$healthy = !in_array(false, $checks, true);
$report = [
    'name' => 'CI_ROOT_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_TO_BACKEND_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_CONNECTED',
    'direction' => 'root_to_backend',
    'area' => 'backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem',
    'checks' => $checks,
    'connected' => $healthy,
];
echo json_encode($report, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES).PHP_EOL;
exit($healthy ? 0 : 1);
