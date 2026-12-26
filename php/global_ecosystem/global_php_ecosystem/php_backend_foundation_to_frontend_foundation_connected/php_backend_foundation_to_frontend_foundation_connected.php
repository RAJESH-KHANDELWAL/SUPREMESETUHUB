<?php
/** php_backend_foundation_to_frontend_foundation_connected structural connection check. */
$repoRoot = dirname(__DIR__, 4);
$source = $repoRoot . DIRECTORY_SEPARATOR . str_replace('/', DIRECTORY_SEPARATOR, 'backend/foundation');
$target = $repoRoot . DIRECTORY_SEPARATOR . str_replace('/', DIRECTORY_SEPARATOR, 'frontend/foundation');
$checks = [
    'source' => is_dir($source),
    'target' => is_dir($target),
];
$connected = !in_array(false, $checks, true);
$report = [
    'name' => 'php_backend_foundation_to_frontend_foundation_connected',
    'category' => 'php',
    'source' => 'backend/foundation',
    'target' => 'frontend/foundation',
    'checks' => $checks,
    'connected' => $connected,
];
echo json_encode($report, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES) . PHP_EOL;
exit($connected ? 0 : 1);
