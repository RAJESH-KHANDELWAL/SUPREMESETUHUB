<?php
/** php_frontend_global_foundation_ecosystem_to_backend_global_foundation_ecosystem_connected structural connection check. */
$repoRoot = dirname(__DIR__, 4);
$source = $repoRoot . DIRECTORY_SEPARATOR . str_replace('/', DIRECTORY_SEPARATOR, 'frontend/foundation/global_ecosystem/global_foundation_ecosystem');
$target = $repoRoot . DIRECTORY_SEPARATOR . str_replace('/', DIRECTORY_SEPARATOR, 'backend/foundation/global_ecosystem/global_foundation_ecosystem');
$checks = [
    'source' => is_dir($source),
    'target' => is_dir($target),
];
$connected = !in_array(false, $checks, true);
$report = [
    'name' => 'php_frontend_global_foundation_ecosystem_to_backend_global_foundation_ecosystem_connected',
    'category' => 'php',
    'source' => 'frontend/foundation/global_ecosystem/global_foundation_ecosystem',
    'target' => 'backend/foundation/global_ecosystem/global_foundation_ecosystem',
    'checks' => $checks,
    'connected' => $connected,
];
echo json_encode($report, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES) . PHP_EOL;
exit($connected ? 0 : 1);
