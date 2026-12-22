<?php
/** ROOT_GLOBAL_FOUNDATION_ECOSYSTEM_TO_FRONTEND_GLOBAL_FOUNDATION_ECOSYSTEM_CONNECTED structural connection check (continuous_integration). */
$directory = __DIR__;
$root = null;
while ($directory !== dirname($directory)) {
    if (is_file($directory . '/foundation/manager.py') && is_file($directory . '/frontend/foundation/manager.py')) { $root = $directory; break; }
    $directory = dirname($directory);
}
if ($root === null) { fwrite(STDERR, "Repository root with Root and Frontend Foundation managers was not found." . PHP_EOL); exit(1); }
$checks = [
    'root_foundation_manager_python' => is_file($root . '/foundation/global_ecosystem/global_foundation_ecosystem/manager.py'),
    'root_foundation_manager_php' => is_file($root . '/foundation/global_ecosystem/global_foundation_ecosystem/manager.php'),
    'frontend_foundation_manager_python' => is_file($root . '/frontend/foundation/global_ecosystem/global_foundation_ecosystem/manager.py'),
    'frontend_foundation_manager_php' => is_file($root . '/frontend/foundation/global_ecosystem/global_foundation_ecosystem/manager.php'),
    'root_layer_directory' => is_dir($root . '/continuous_integration'),
    'frontend_layer_directory' => is_dir($root . '/frontend/continuous_integration'),
];
$healthy = !in_array(false, $checks, true);
$report = ['name'=>'ROOT_GLOBAL_FOUNDATION_ECOSYSTEM_TO_FRONTEND_GLOBAL_FOUNDATION_ECOSYSTEM_CONNECTED','area'=>'continuous_integration','direction'=>'root_to_frontend','checks'=>$checks,'connected'=>$healthy];
echo json_encode($report, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES) . PHP_EOL;
exit($healthy ? 0 : 1);
