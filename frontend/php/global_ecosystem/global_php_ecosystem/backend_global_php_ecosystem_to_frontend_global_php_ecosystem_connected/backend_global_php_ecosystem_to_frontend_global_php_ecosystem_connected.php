<?php
declare(strict_types=1);
$directory = __DIR__; $root = null;
while ($directory !== dirname($directory)) {
    if (is_dir($directory . '/backend') && is_dir($directory . '/frontend')) { $root = $directory; break; }
    $directory = dirname($directory);
}
if ($root === null) { fwrite(STDERR, 'Repository root not found.' . PHP_EOL); exit(1); }
$checks = [];
$checks['backend_global_php_ecosystem_directory'] = is_dir($root . '/backend/php/global_ecosystem/global_php_ecosystem');
$checks['frontend_global_php_ecosystem_directory'] = is_dir($root . '/frontend/php/global_ecosystem/global_php_ecosystem');
$connected = !in_array(false, $checks, true);
echo json_encode(['name' => 'BACKEND_GLOBAL_PHP_ECOSYSTEM_TO_FRONTEND_GLOBAL_PHP_ECOSYSTEM_CONNECTED', 'direction' => 'backend_to_frontend', 'checks' => $checks, 'connected' => $connected], JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES) . PHP_EOL;
exit($connected ? 0 : 1);
