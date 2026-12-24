<?php
/** CI_FRONTEND_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_TO_BACKEND_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_CONNECTED CI connection validator. */
$directory = __DIR__;
$root = null;
while ($directory !== dirname($directory)) {
    if (is_file($directory.'/frontend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.py') && is_file($directory.'/backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.py')) {
        $root = $directory;
        break;
    }
    $directory = dirname($directory);
}
if ($root === null) {
    fwrite(STDERR, "Repository root containing both frontend and backend infrastructure managers was not found.".PHP_EOL);
    exit(1);
}
$checks = [
    'frontend_infrastructure_ecosystem' => is_dir($root.'/frontend/infrastructure/global_ecosystem/global_infrastructure_ecosystem'),
    'backend_infrastructure_ecosystem' => is_dir($root.'/backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem'),
    'frontend_manager_py' => is_file($root.'/frontend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.py'),
    'frontend_manager_php' => is_file($root.'/frontend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.php'),
    'backend_manager_py' => is_file($root.'/backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.py'),
    'backend_manager_php' => is_file($root.'/backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.php'),
    'backend_global_ci_area' => is_dir($root.'/backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem'),
];
$healthy = !in_array(false, $checks, true);
$report = [
    'name' => 'CI_FRONTEND_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_TO_BACKEND_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_CONNECTED',
    'direction' => 'frontend_to_backend',
    'ecosystem' => 'infrastructure/global_ecosystem/global_infrastructure_ecosystem',
    'area' => 'backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem',
    'checks' => $checks,
    'connected' => $healthy,
];
echo json_encode($report, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES).PHP_EOL;
exit($healthy ? 0 : 1);
