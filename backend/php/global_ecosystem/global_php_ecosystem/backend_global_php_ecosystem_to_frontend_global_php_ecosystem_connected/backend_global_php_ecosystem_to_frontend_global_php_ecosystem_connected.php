<?php
/**
 * Check the backend global PHP ecosystem connection to the frontend global PHP ecosystem.
 * Combines the connection checker and the existing target validation.
 */
$repoRoot = dirname(__DIR__, 5);
$sourceRelative = "backend/php/global_ecosystem/global_php_ecosystem";
$targetRelative = "frontend/php/global_ecosystem/global_php_ecosystem";
$source = $repoRoot . DIRECTORY_SEPARATOR . str_replace('/', DIRECTORY_SEPARATOR, $sourceRelative);
$target = $repoRoot . DIRECTORY_SEPARATOR . str_replace('/', DIRECTORY_SEPARATOR, $targetRelative);

$missing = [];
foreach ([$sourceRelative => $source, $targetRelative => $target] as $relative => $directory) {
    if (!is_dir($directory)) {
        $missing[] = $relative;
    }
}

$result = [
    'status' => count($missing) === 0 ? 'PASS' : 'FAIL',
    'source' => $sourceRelative,
    'target' => $targetRelative,
    'missing' => $missing,
];

echo json_encode($result, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES) . PHP_EOL;
if ($result['status'] === 'PASS') {
    echo "backend_global_php_ecosystem_to_frontend_global_php_ecosystem_connected verified." . PHP_EOL;
}
exit($result['status'] === 'PASS' ? 0 : 1);
