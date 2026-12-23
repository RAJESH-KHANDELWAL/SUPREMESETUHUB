<?php
/** Validate the PHP global ecosystem connection: frontend_global_php_ecosystem_to_backend_global_php_ecosystem_connected. */
$connectionName = basename(__DIR__);
$parts = explode('_to_', substr($connectionName, 0, -strlen('_connected')), 2);
if (count($parts) !== 2) {
    fwrite(STDERR, "Invalid connection folder name" . PHP_EOL);
    exit(1);
}
$sourceSide = strpos($parts[0], 'root_') === 0 ? 'root' : (strpos($parts[0], 'frontend_') === 0 ? 'frontend' : null);
$targetSide = strpos($parts[1], 'root_') === 0 ? 'root' : (strpos($parts[1], 'frontend_') === 0 ? 'frontend' : null);
if ($sourceSide === null || $targetSide === null || $sourceSide === $targetSide) {
    fwrite(STDERR, "Expected one Root endpoint and one Frontend endpoint" . PHP_EOL);
    exit(1);
}
$repositoryRoot = dirname(__DIR__, 5);
$layerRoot = "php/global_ecosystem/global_php_ecosystem";
$sourceRelative = $sourceSide === 'root' ? $layerRoot : 'frontend/' . $layerRoot;
$targetRelative = $targetSide === 'root' ? $layerRoot : 'frontend/' . $layerRoot;
$sourceDirectory = $repositoryRoot . DIRECTORY_SEPARATOR . str_replace('/', DIRECTORY_SEPARATOR, $sourceRelative);
$targetDirectory = $repositoryRoot . DIRECTORY_SEPARATOR . str_replace('/', DIRECTORY_SEPARATOR, $targetRelative);
$sourceConnection = $sourceDirectory . DIRECTORY_SEPARATOR . $connectionName;
$targetConnection = $targetDirectory . DIRECTORY_SEPARATOR . $connectionName;
$requiredFiles = array($connectionName . '.py', $connectionName . '.php');
$missing = array();
foreach (array($sourceDirectory, $targetDirectory, $sourceConnection, $targetConnection) as $directory) {
    if (!is_dir($directory)) { $missing[] = $directory; }
}
foreach (array($sourceConnection, $targetConnection) as $directory) {
    foreach ($requiredFiles as $filename) {
        if (!is_file($directory . DIRECTORY_SEPARATOR . $filename)) {
            $missing[] = $directory . DIRECTORY_SEPARATOR . $filename;
        }
    }
}
$result = array(
    'status' => empty($missing) ? 'PASS' : 'FAIL',
    'connection' => $connectionName,
    'source' => $sourceRelative,
    'target' => $targetRelative,
    'verified_files' => $requiredFiles,
    'missing' => $missing
);
echo json_encode($result, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES) . PHP_EOL;
exit(empty($missing) ? 0 : 1);
