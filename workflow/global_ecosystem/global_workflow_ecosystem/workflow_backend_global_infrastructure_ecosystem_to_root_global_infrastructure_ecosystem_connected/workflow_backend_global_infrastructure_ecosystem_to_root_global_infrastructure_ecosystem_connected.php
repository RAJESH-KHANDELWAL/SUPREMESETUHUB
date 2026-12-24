<?php
/** GLOBAL INFRASTRUCTURE workflow connection check. */
$directory = __DIR__;
$root = null;
while ($directory !== dirname($directory)) {
    if (is_file($directory . '/infrastructure/manager.py') && is_file($directory . '/backend/infrastructure/manager.py')) { $root = $directory; break; }
    $directory = dirname($directory);
}
if ($root === null) { fwrite(STDERR, "Repository root with Infrastructure managers was not found." . PHP_EOL); exit(1); }
$paths = [
    'root_global_infrastructure_python' => [$root . '/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.py', true],
    'root_global_infrastructure_php' => [$root . '/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.php', true],
    'backend_global_infrastructure_python' => [$root . '/backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.py', true],
    'backend_global_infrastructure_php' => [$root . '/backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.php', true],
    'root_category' => [$root . '/workflow/global_ecosystem/global_workflow_ecosystem', false],
    'backend_category' => [$root . '/backend/workflow/global_ecosystem/global_workflow_ecosystem', false],
];
$checks = [];
foreach ($paths as $name => [$path, $isFile]) { $checks[$name] = $isFile ? is_file($path) : is_dir($path); }
$healthy = !in_array(false, $checks, true);
$report = ['name'=>'WORKFLOW_BACKEND_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_TO_ROOT_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_CONNECTED','area'=>'workflow','category'=>'global_infrastructure_ecosystem','direction'=>'backend_to_root','checks'=>$checks,'connected'=>$healthy];
echo json_encode($report, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES) . PHP_EOL;
exit($healthy ? 0 : 1);
