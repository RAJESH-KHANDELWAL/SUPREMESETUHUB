<?php
declare(strict_types=1);
$directory = __DIR__; $root = null;
while ($directory !== dirname($directory)) {
    if (is_dir($directory . '/backend') && is_dir($directory . '/frontend')) { $root = $directory; break; }
    $directory = dirname($directory);
}
if ($root === null) { fwrite(STDERR, 'Repository root not found.' . PHP_EOL); exit(1); }
$checks = [];
$checks['backend_category_directory'] = is_dir($root . '/backend/foundation');
$checks['backend_manager_py'] = is_file($root . '/backend/foundation/manager.py');
$checks['backend_manager_php'] = is_file($root . '/backend/foundation/manager.php');
$checks['frontend_category_directory'] = is_dir($root . '/frontend/foundation');
$checks['frontend_manager_py'] = is_file($root . '/frontend/foundation/manager.py');
$checks['frontend_manager_php'] = is_file($root . '/frontend/foundation/manager.php');
$connected = !in_array(false, $checks, true);
echo json_encode(['name' => 'PHP_BACKEND_FOUNDATION_TO_FRONTEND_FOUNDATION_CONNECTED', 'direction' => 'backend_to_frontend', 'checks' => $checks, 'connected' => $connected], JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES) . PHP_EOL;
exit($connected ? 0 : 1);
