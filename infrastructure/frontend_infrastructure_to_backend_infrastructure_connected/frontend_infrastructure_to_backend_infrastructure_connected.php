<?php
/** FRONTEND_INFRASTRUCTURE_TO_BACKEND_INFRASTRUCTURE_CONNECTED direct Infrastructure connection check (php). */
$directory = __DIR__;
$root = null;
while ($directory !== dirname($directory)) {
    if (is_file($directory.'/infrastructure/manager.py') && is_file($directory.'/infrastructure/manager.php')) { $root = $directory; break; }
    $directory = dirname($directory);
}
if ($root === null) { fwrite(STDERR, "Repository root with Infrastructure managers was not found.".PHP_EOL); exit(1); }
$checks = [
    'root_infrastructure_manager_python' => is_file($root.'/infrastructure/manager.py'),
    'root_infrastructure_manager_php' => is_file($root.'/infrastructure/manager.php'),
    'backend_infrastructure_manager_python' => is_file($root.'/backend/infrastructure/manager.py'),
    'backend_infrastructure_manager_php' => is_file($root.'/backend/infrastructure/manager.php'),
    'frontend_infrastructure_manager_python' => is_file($root.'/frontend/infrastructure/manager.py'),
    'frontend_infrastructure_manager_php' => is_file($root.'/frontend/infrastructure/manager.php'),
    'root_area' => is_dir($root.'/php'),
    'backend_area' => is_dir($root.'/backend/php'),
    'frontend_area' => is_dir($root.'/frontend/php'),
];
$direction = 'frontend_to_backend';
if ($direction === 'backend_to_root' || $direction === 'root_to_backend') {
    $selected = ['root_infrastructure_manager_python','root_infrastructure_manager_php','backend_infrastructure_manager_python','backend_infrastructure_manager_php','root_area','backend_area'];
} elseif ($direction === 'frontend_to_root' || $direction === 'root_to_frontend') {
    $selected = ['root_infrastructure_manager_python','root_infrastructure_manager_php','frontend_infrastructure_manager_python','frontend_infrastructure_manager_php','root_area','frontend_area'];
} else {
    $selected = ['backend_infrastructure_manager_python','backend_infrastructure_manager_php','frontend_infrastructure_manager_python','frontend_infrastructure_manager_php','backend_area','frontend_area'];
}
$selectedChecks = [];
foreach ($selected as $key) { $selectedChecks[$key] = $checks[$key]; }
$healthy = !in_array(false, $selectedChecks, true);
$report = ['name'=>'FRONTEND_INFRASTRUCTURE_TO_BACKEND_INFRASTRUCTURE_CONNECTED','area'=>'php','direction'=>$direction,'checks'=>$selectedChecks,'connected'=>$healthy];
echo json_encode($report, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES).PHP_EOL;
exit($healthy ? 0 : 1);
