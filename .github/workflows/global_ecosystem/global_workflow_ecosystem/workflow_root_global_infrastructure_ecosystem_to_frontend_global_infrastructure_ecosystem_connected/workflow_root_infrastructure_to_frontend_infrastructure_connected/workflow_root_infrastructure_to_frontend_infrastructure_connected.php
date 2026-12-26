<?php
/** Root Global Infrastructure to Frontend Global Infrastructure connection check. */
$directory = __DIR__;
$root = null;
while ($directory !== dirname($directory)) {
    if (is_file($directory . '/infrastructure/manager.py') && is_file($directory . '/frontend/infrastructure/manager.py')) { $root = $directory; break; }
    $directory = dirname($directory);
}
if ($root === null) { fwrite(STDERR, "Repository root with Root and Frontend Infrastructure managers was not found." . PHP_EOL); exit(1); }
$paths = [
    'root_global_infrastructure_python' => [$root . '/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.py', true],
    'root_global_infrastructure_php' => [$root . '/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.php', true],
    'frontend_global_infrastructure_python' => [$root . '/frontend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.py', true],
    'frontend_global_infrastructure_php' => [$root . '/frontend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.php', true],
    'root_category' => [$root . '/workflow/global_ecosystem/global_workflow_ecosystem', false],
    'frontend_category' => [$root . '/frontend/workflow/global_ecosystem/global_workflow_ecosystem', false],
];
$checks = [];
foreach ($paths as $name => [$path, $isFile]) { $checks[$name] = $isFile ? is_file($path) : is_dir($path); }
$healthy = !in_array(false, $checks, true);
$report = [
    'name' => 'WORKFLOW_ROOT_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_TO_FRONTEND_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_CONNECTED',
    'area' => 'workflow',
    'category' => 'global_infrastructure_ecosystem',
    'direction' => 'root_to_frontend',
    'checks' => $checks,
    'connected' => $healthy,
];
echo json_encode($report, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES) . PHP_EOL;
exit($healthy ? 0 : 1);
