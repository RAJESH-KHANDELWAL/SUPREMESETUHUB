<?php
/** CI_FRONTEND_GLOBAL_FOUNDATION_ECOSYSTEM_TO_BACKEND_GLOBAL_FOUNDATION_ECOSYSTEM_CONNECTED CI connection validator. */
$directory = __DIR__;
$root = null;
while ($directory !== dirname($directory)) {
    if (is_file($directory.'/frontend/foundation/global_ecosystem/global_foundation_ecosystem/manager.py') && is_file($directory.'/backend/foundation/global_ecosystem/global_foundation_ecosystem/manager.py')) {
        $root = $directory;
        break;
    }
    $directory = dirname($directory);
}
if ($root === null) {
    fwrite(STDERR, "Repository root containing both frontend and backend foundation managers was not found.".PHP_EOL);
    exit(1);
}
$checks = [
    'frontend_foundation_ecosystem' => is_dir($root.'/frontend/foundation/global_ecosystem/global_foundation_ecosystem'),
    'backend_foundation_ecosystem' => is_dir($root.'/backend/foundation/global_ecosystem/global_foundation_ecosystem'),
    'frontend_manager_py' => is_file($root.'/frontend/foundation/global_ecosystem/global_foundation_ecosystem/manager.py'),
    'frontend_manager_php' => is_file($root.'/frontend/foundation/global_ecosystem/global_foundation_ecosystem/manager.php'),
    'backend_manager_py' => is_file($root.'/backend/foundation/global_ecosystem/global_foundation_ecosystem/manager.py'),
    'backend_manager_php' => is_file($root.'/backend/foundation/global_ecosystem/global_foundation_ecosystem/manager.php'),
    'backend_global_ci_area' => is_dir($root.'/backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem'),
];
$healthy = !in_array(false, $checks, true);
$report = [
    'name' => 'CI_FRONTEND_GLOBAL_FOUNDATION_ECOSYSTEM_TO_BACKEND_GLOBAL_FOUNDATION_ECOSYSTEM_CONNECTED',
    'direction' => 'frontend_to_backend',
    'ecosystem' => 'foundation/global_ecosystem/global_foundation_ecosystem',
    'area' => 'backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem',
    'checks' => $checks,
    'connected' => $healthy,
];
echo json_encode($report, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES).PHP_EOL;
exit($healthy ? 0 : 1);
