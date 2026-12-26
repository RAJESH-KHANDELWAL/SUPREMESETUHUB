<?php
/** FRONTEND GLOBAL FOUNDATION ECOSYSTEM TO BACKEND GLOBAL FOUNDATION ECOSYSTEM connection check (php). */
$directory = __DIR__;
$root = null;
while ($directory !== dirname($directory)) {
    $frontend = $directory.'/frontend/foundation/global_ecosystem/global_foundation_ecosystem';
    $backend = $directory.'/backend/foundation/global_ecosystem/global_foundation_ecosystem';
    if (is_dir($frontend) && is_dir($backend)) { $root = $directory; break; }
    $directory = dirname($directory);
}
if ($root === null) {
    fwrite(STDERR, "Repository root containing Frontend and Backend Global Foundation Ecosystems was not found.".PHP_EOL);
    exit(1);
}
$frontend = $root.'/frontend/foundation/global_ecosystem/global_foundation_ecosystem';
$backend = $root.'/backend/foundation/global_ecosystem/global_foundation_ecosystem';
$checks = [
    'frontend_global_foundation_ecosystem' => is_dir($frontend),
    'backend_global_foundation_ecosystem' => is_dir($backend),
    'frontend_global_foundation_manager_python' => is_file($frontend.'/manager.py'),
    'frontend_global_foundation_manager_php' => is_file($frontend.'/manager.php'),
    'backend_global_foundation_manager_python' => is_file($backend.'/manager.py'),
    'backend_global_foundation_manager_php' => is_file($backend.'/manager.php'),
    'frontend_php_category' => is_dir($root.'/frontend/php'),
    'backend_php_category' => is_dir($root.'/backend/php'),
];
$healthy = !in_array(false, $checks, true);
$report = ['name'=>'FRONTEND_GLOBAL_FOUNDATION_ECOSYSTEM_TO_BACKEND_GLOBAL_FOUNDATION_ECOSYSTEM_CONNECTED','area'=>'php','direction'=>'frontend_to_backend','checks'=>$checks,'connected'=>$healthy];
echo json_encode($report, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES).PHP_EOL;
exit($healthy ? 0 : 1);
