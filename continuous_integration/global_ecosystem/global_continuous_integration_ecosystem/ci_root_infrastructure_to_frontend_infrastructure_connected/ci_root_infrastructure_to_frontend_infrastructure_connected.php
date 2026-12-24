<?php
/** Structural check for root Infrastructure to frontend Infrastructure. */
declare(strict_types=1);
$dir = __DIR__;
$root = null;
while (true) {
    if (is_file($dir . '/infrastructure/manager.py') && is_file($dir . '/backend/infrastructure/manager.py') && is_file($dir . '/frontend/infrastructure/manager.py')) { $root = $dir; break; }
    $parent = dirname($dir);
    if ($parent === $dir) break;
    $dir = $parent;
}
$checks = ['repository_root_found' => $root !== null];
if ($root !== null) {
    $checks += [
        'root_infrastructure_python' => is_file($root . '/infrastructure/manager.py'),
        'root_infrastructure_php' => is_file($root . '/infrastructure/manager.php'),
        'backend_infrastructure_python' => is_file($root . '/backend/infrastructure/manager.py'),
        'backend_infrastructure_php' => is_file($root . '/backend/infrastructure/manager.php'),
        'frontend_infrastructure_python' => is_file($root . '/frontend/infrastructure/manager.py'),
        'frontend_infrastructure_php' => is_file($root . '/frontend/infrastructure/manager.php'),
        'root_ci_area' => is_dir($root . '/continuous_integration'),
        'backend_ci_area' => is_dir($root . '/backend/continuous_integration'),
        'frontend_ci_area' => is_dir($root . '/frontend/continuous_integration'),
    ];
}
$healthy = !in_array(false, $checks, true);
$report = ['name' => 'CI_ROOT_INFRASTRUCTURE_TO_FRONTEND_INFRASTRUCTURE_CONNECTED', 'direction' => 'root_to_frontend', 'checks' => $checks, 'connected' => $healthy];
echo json_encode($report, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES) . PHP_EOL;
exit($healthy ? 0 : 1);
