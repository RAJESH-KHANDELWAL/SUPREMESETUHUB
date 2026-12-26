<?php
/** php_frontend_global_infrastructure_ecosystem_to_backend_global_infrastructure_ecosystem_connected structural connection check. */
$repoRoot = dirname(__DIR__, 4);
$source = $repoRoot . DIRECTORY_SEPARATOR . str_replace('/', DIRECTORY_SEPARATOR, 'frontend/infrastructure/global_ecosystem/global_infrastructure_ecosystem');
$target = $repoRoot . DIRECTORY_SEPARATOR . str_replace('/', DIRECTORY_SEPARATOR, 'backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem');
$checks = [
    'source' => is_dir($source),
    'target' => is_dir($target),
];
$connected = !in_array(false, $checks, true);
$report = [
    'name' => 'php_frontend_global_infrastructure_ecosystem_to_backend_global_infrastructure_ecosystem_connected',
    'category' => 'php',
    'source' => 'frontend/infrastructure/global_ecosystem/global_infrastructure_ecosystem',
    'target' => 'backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem',
    'checks' => $checks,
    'connected' => $connected,
];
echo json_encode($report, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES) . PHP_EOL;
exit($connected ? 0 : 1);
