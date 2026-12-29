<?php
/** ROOT GLOBAL FOUNDATION ECOSYSTEM TO BACKEND GLOBAL FOUNDATION ECOSYSTEM connection check (workflow). */
$directory = __DIR__;
$root = null;
while ($directory !== dirname($directory)) {
    $rootEcosystem = $directory . '/foundation/global_ecosystem/global_foundation_ecosystem';
    $backendEcosystem = $directory . '/backend/foundation/global_ecosystem/global_foundation_ecosystem';
    if (is_dir($rootEcosystem) && is_dir($backendEcosystem)) { $root = $directory; break; }
    $directory = dirname($directory);
}
if ($root === null) {
    fwrite(STDERR, "Repository root containing both Global Foundation Ecosystems was not found." . PHP_EOL);
    exit(1);
}
$checks = [
    'root_global_foundation_ecosystem' => is_dir($root . '/foundation/global_ecosystem/global_foundation_ecosystem'),
    'backend_global_foundation_ecosystem' => is_dir($root . '/backend/foundation/global_ecosystem/global_foundation_ecosystem'),
    'backend_global_foundation_manager_python' => is_file($root . '/backend/foundation/global_ecosystem/global_foundation_ecosystem/manager.py'),
    'backend_global_foundation_manager_php' => is_file($root . '/backend/foundation/global_ecosystem/global_foundation_ecosystem/manager.php'),
    'root_area' => is_dir($root . '/' . "workflow/global_ecosystem/global_workflow_ecosystem"),
    'backend_area' => is_dir($root . '/backend/' . "workflow/global_ecosystem/global_workflow_ecosystem"),
];
$healthy = !in_array(false, $checks, true);
$report = [
    'name' => "ROOT_GLOBAL_FOUNDATION_ECOSYSTEM_TO_BACKEND_GLOBAL_FOUNDATION_ECOSYSTEM",
    'area' => "workflow/global_ecosystem/global_workflow_ecosystem",
    'direction' => "root_to_backend",
    'checks' => $checks,
    'connected' => $healthy,
];
echo json_encode($report, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES) . PHP_EOL;
exit($healthy ? 0 : 1);
