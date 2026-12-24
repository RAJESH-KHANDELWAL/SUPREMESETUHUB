<?php
/** Verify the Frontend to Root CI connection. */
$connectionName = 'frontend_continuous_integration_to_root_continuous_integration_connected';
$sourceSide = 'frontend';
$targetSide = 'root';

$repositoryRoot = null;
$directory = __DIR__;
while (true) {
    $hasGit = is_dir($directory . DIRECTORY_SEPARATOR . '.git');
    $hasMarkers = is_dir($directory . '/backend') && is_dir($directory . '/foundation') && is_dir($directory . '/frontend');
    if ($hasGit || $hasMarkers) { $repositoryRoot = $directory; break; }
    $parent = dirname($directory);
    if ($parent === $directory) { break; }
    $directory = $parent;
}
if ($repositoryRoot === null) {
    echo json_encode(array('status'=>'FAIL','connection'=>$connectionName,'reason'=>'Repository root not found'), JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES) . PHP_EOL;
    exit(1);
}

$layer = 'continuous_integration';
$sourceRelative = $sourceSide === 'root' ? $layer : 'frontend/' . $layer;
$targetRelative = $targetSide === 'root' ? $layer : 'frontend/' . $layer;
$sourceDirectory = $repositoryRoot . '/' . $sourceRelative . '/' . $connectionName;
$targetDirectory = $repositoryRoot . '/' . $targetRelative . '/' . $connectionName;
$requiredFiles = array($connectionName . '.py', $connectionName . '.php');
$missing = array();

foreach (array($sourceDirectory, $targetDirectory) as $folder) {
    if (!is_dir($folder)) {
        $missing[] = ltrim(substr($folder, strlen($repositoryRoot)), '/');
        continue;
    }
    foreach ($requiredFiles as $filename) {
        $path = $folder . '/' . $filename;
        if (!is_file($path)) { $missing[] = ltrim(substr($path, strlen($repositoryRoot)), '/'); }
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
