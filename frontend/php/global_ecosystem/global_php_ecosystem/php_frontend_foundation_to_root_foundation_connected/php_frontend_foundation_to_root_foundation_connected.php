<?php
declare(strict_types=1);
$directory = __DIR__; $root = null;
while ($directory !== dirname($directory)) {
    if (is_dir($directory . '/backend') && is_dir($directory . '/frontend')) { $root = $directory; break; }
    $directory = dirname($directory);
}
if ($root === null) { fwrite(STDERR, 'Repository root not found.' . PHP_EOL); exit(1); }
$checks = [];
$checks['frontend_category_directory'] = is_dir($root . '/frontend/foundation');
$checks['frontend_manager_py'] = is_file($root . '/frontend/foundation/manager.py');
$checks['frontend_manager_php'] = is_file($root . '/frontend/foundation/manager.php');
$checks['root_category_directory'] = is_dir($root . '/foundation');
$checks['root_manager_py'] = is_file($root . '/foundation/manager.py');
$checks['root_manager_php'] = is_file($root . '/foundation/manager.php');
$connected = !in_array(false, $checks, true);
echo json_encode(['name' => 'PHP_FRONTEND_FOUNDATION_TO_ROOT_FOUNDATION_CONNECTED', 'direction' => 'frontend_to_root', 'checks' => $checks, 'connected' => $connected], JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES) . PHP_EOL;
exit($connected ? 0 : 1);
