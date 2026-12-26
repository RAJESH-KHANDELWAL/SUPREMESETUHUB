<?php
/** frontend_global_php_ecosystem_to_backend_global_php_ecosystem_connected structural connection check. */
$repoRoot = dirname(__DIR__, 4);
$source = $repoRoot . DIRECTORY_SEPARATOR . str_replace('/', DIRECTORY_SEPARATOR, 'frontend/php/global_ecosystem/global_php_ecosystem');
$target = $repoRoot . DIRECTORY_SEPARATOR . str_replace('/', DIRECTORY_SEPARATOR, 'backend/php/global_ecosystem/global_php_ecosystem');
$checks = [
    'source' => is_dir($source),
    'target' => is_dir($target),
];
$connected = !in_array(false, $checks, true);
$report = [
    'name' => 'frontend_global_php_ecosystem_to_backend_global_php_ecosystem_connected',
    'category' => 'php',
    'source' => 'frontend/php/global_ecosystem/global_php_ecosystem',
    'target' => 'backend/php/global_ecosystem/global_php_ecosystem',
    'checks' => $checks,
    'connected' => $connected,
];
echo json_encode($report, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES) . PHP_EOL;
exit($connected ? 0 : 1);
