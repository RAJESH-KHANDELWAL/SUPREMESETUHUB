<?php
declare(strict_types=1);
$directory = __DIR__; $root = null;
while ($directory !== dirname($directory)) {
    if (is_dir($directory . '/backend') && is_dir($directory . '/frontend')) { $root = $directory; break; }
    $directory = dirname($directory);
}
if ($root === null) { fwrite(STDERR, 'Repository root not found.' . PHP_EOL); exit(1); }
$checks = [];
$checks['backend_category_directory'] = is_dir($root . '/backend/infrastructure');
$checks['backend_manager_py'] = is_file($root . '/backend/infrastructure/manager.py');
$checks['backend_manager_php'] = is_file($root . '/backend/infrastructure/manager.php');
$checks['frontend_category_directory'] = is_dir($root . '/frontend/infrastructure');
$checks['frontend_manager_py'] = is_file($root . '/frontend/infrastructure/manager.py');
$checks['frontend_manager_php'] = is_file($root . '/frontend/infrastructure/manager.php');
$connected = !in_array(false, $checks, true);
echo json_encode(['name' => 'PHP_BACKEND_INFRASTRUCTURE_TO_FRONTEND_INFRASTRUCTURE_CONNECTED', 'direction' => 'backend_to_frontend', 'checks' => $checks, 'connected' => $connected], JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES) . PHP_EOL;
exit($connected ? 0 : 1);
