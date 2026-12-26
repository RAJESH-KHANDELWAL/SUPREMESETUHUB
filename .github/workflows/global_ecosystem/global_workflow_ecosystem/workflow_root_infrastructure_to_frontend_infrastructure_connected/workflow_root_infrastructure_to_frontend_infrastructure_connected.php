<?php
/** Root Infrastructure to Frontend Infrastructure connection check. */
$directory = __DIR__;
$root = null;
while ($directory !== dirname($directory)) {
    if (is_file($directory . '/infrastructure/manager.py') && is_file($directory . '/frontend/infrastructure/manager.py')) { $root = $directory; break; }
    $directory = dirname($directory);
}
if ($root === null) { fwrite(STDERR, "Repository root with Root and Frontend Infrastructure managers was not found." . PHP_EOL); exit(1); }
$paths = [
    'root_infrastructure_python' => [$root . '/infrastructure/manager.py', true],
    'root_infrastructure_php' => [$root . '/infrastructure/manager.php', true],
    'frontend_infrastructure_python' => [$root . '/frontend/infrastructure/manager.py', true],
    'frontend_infrastructure_php' => [$root . '/frontend/infrastructure/manager.php', true],
    'root_category' => [$root . '/workflow', false],
    'frontend_category' => [$root . '/frontend/workflow', false],
];
$checks = [];
foreach ($paths as $name => [$path, $isFile]) { $checks[$name] = $isFile ? is_file($path) : is_dir($path); }
$healthy = !in_array(false, $checks, true);
$report = [
    'name' => 'WORKFLOW_ROOT_INFRASTRUCTURE_TO_FRONTEND_INFRASTRUCTURE_CONNECTED',
    'area' => 'workflow',
    'category' => 'infrastructure',
    'direction' => 'root_to_frontend',
    'checks' => $checks,
    'connected' => $healthy,
];
echo json_encode($report, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES) . PHP_EOL;
exit($healthy ? 0 : 1);
