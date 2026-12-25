<?php
/** FRONTEND_INFRASTRUCTURE_TO_ROOT_INFRASTRUCTURE_CONNECTED structural connection check (php). */
$directory = __DIR__;
$root = null;
while ($directory !== dirname($directory)) {
    if (is_file($directory . '/infrastructure/manager.py') && is_file($directory . '/frontend/infrastructure/manager.py')) { $root = $directory; break; }
    $directory = dirname($directory);
}
if ($root === null) { fwrite(STDERR, "Repository root with Root and Frontend Infrastructure managers was not found." . PHP_EOL); exit(1); }
$checks = [
    'root_infrastructure_manager_python' => is_file($root . '/infrastructure/manager.py'),
    'root_infrastructure_manager_php' => is_file($root . '/infrastructure/manager.php'),
    'frontend_infrastructure_manager_python' => is_file($root . '/frontend/infrastructure/manager.py'),
    'frontend_infrastructure_manager_php' => is_file($root . '/frontend/infrastructure/manager.php'),
    'root_layer_directory' => is_dir($root . '/php'),
    'frontend_layer_directory' => is_dir($root . '/frontend/php'),
];
$healthy = !in_array(false, $checks, true);
$report = ['name'=>'FRONTEND_INFRASTRUCTURE_TO_ROOT_INFRASTRUCTURE_CONNECTED','area'=>'php','direction'=>'frontend_to_root','checks'=>$checks,'connected'=>$healthy];
echo json_encode($report, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES) . PHP_EOL;
exit($healthy ? 0 : 1);
