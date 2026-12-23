<?php
/** BACKEND Foundation to ROOT Foundation connection check (workflow). */
$directory = __DIR__;
$root = null;
while ($directory !== dirname($directory)) {
    if (is_file($directory . '/foundation/manager.py') && is_file($directory . '/backend/foundation/manager.py')) { $root = $directory; break; }
    $directory = dirname($directory);
}
if ($root === null) { fwrite(STDERR, "Repository root with both Foundation managers was not found." . PHP_EOL); exit(1); }
$paths = [
    'root_foundation_python' => [$root . '/foundation/manager.py', true],
    'root_foundation_php' => [$root . '/foundation/manager.php', true],
    'backend_foundation_python' => [$root . '/backend/foundation/manager.py', true],
    'backend_foundation_php' => [$root . '/backend/foundation/manager.php', true],
    'root_category' => [$root . '/workflow', false],
    'backend_category' => [$root . '/backend/workflow', false],
];
$checks = [];
foreach ($paths as $name => [$path, $isFile]) { $checks[$name] = $isFile ? is_file($path) : is_dir($path); }
$healthy = !in_array(false, $checks, true);
$report = ['name'=>'BACKEND_FOUNDATION_TO_ROOT_FOUNDATION','area'=>'workflow','category'=>'workflow','direction'=>'backend_to_root','checks'=>$checks,'connected'=>$healthy];
echo json_encode($report, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES) . PHP_EOL;
exit($healthy ? 0 : 1);
