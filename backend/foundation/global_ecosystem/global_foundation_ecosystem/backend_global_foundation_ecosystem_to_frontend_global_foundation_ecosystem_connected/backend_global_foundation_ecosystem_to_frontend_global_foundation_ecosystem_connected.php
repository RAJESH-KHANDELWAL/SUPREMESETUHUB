<?php
/** BACKEND GLOBAL FOUNDATION ECOSYSTEM TO FRONTEND GLOBAL FOUNDATION ECOSYSTEM check (php). */
$directory = __DIR__;
$root = null;
while ($directory !== dirname($directory)) {
    $backend = $directory.'/backend/foundation/global_ecosystem/global_foundation_ecosystem';
    $frontend = $directory.'/frontend/foundation/global_ecosystem/global_foundation_ecosystem';
    if (is_dir($backend) && is_dir($frontend)) { $root = $directory; break; }
    $directory = dirname($directory);
}
if ($root === null) {
    fwrite(STDERR, "Repository root containing Backend and Frontend Global Foundation Ecosystems was not found.".PHP_EOL);
    exit(1);
}
$backend = $root.'/backend/foundation/global_ecosystem/global_foundation_ecosystem';
$frontend = $root.'/frontend/foundation/global_ecosystem/global_foundation_ecosystem';
$checks = [
    'backend_global_foundation_ecosystem' => is_dir($backend),
    'frontend_global_foundation_ecosystem' => is_dir($frontend),
    'backend_global_foundation_manager_python' => is_file($backend.'/manager.py'),
    'backend_global_foundation_manager_php' => is_file($backend.'/manager.php'),
    'frontend_global_foundation_manager_python' => is_file($frontend.'/manager.py'),
    'frontend_global_foundation_manager_php' => is_file($frontend.'/manager.php'),
    'backend_php_category' => is_dir($root.'/backend/php'),
    'frontend_php_category' => is_dir($root.'/frontend/php'),
];
$healthy = !in_array(false, $checks, true);
$report = ['name'=>'BACKEND_GLOBAL_FOUNDATION_ECOSYSTEM_TO_FRONTEND_GLOBAL_FOUNDATION_ECOSYSTEM_CONNECTED','area'=>'php','direction'=>'backend_to_frontend','checks'=>$checks,'connected'=>$healthy];
echo json_encode($report, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES).PHP_EOL;
exit($healthy ? 0 : 1);
