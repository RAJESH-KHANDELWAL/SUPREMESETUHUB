<?php
/** Generic Root <-> Frontend layer connection verifier. */
$connectionName = basename(__DIR__);
$parts = explode('_', $connectionName, 2);
$prefix = $parts[0] ?? '';
$remainder = $parts[1] ?? '';
$layerDirs = ['ci'=>'continuous_integration','workflow'=>'workflow','test'=>'test','py'=>'py','php'=>'php'];
$globalDirs = ['ci'=>'global_continuous_integration_ecosystem','workflow'=>'global_workflow_ecosystem','test'=>'global_test_ecosystem','py'=>'global_py_ecosystem','php'=>'global_php_ecosystem'];

$fail = function (string $reason) use ($connectionName): never {
    echo json_encode(['status'=>'FAIL','connection'=>$connectionName,'reason'=>$reason], JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES) . PHP_EOL;
    exit(1);
};
if (!isset($layerDirs[$prefix]) || !str_contains($remainder, '_to_') || !str_ends_with($remainder, '_connected')) {
    $fail('Connection folder name does not match the required naming convention');
}
$withoutSuffix = substr($remainder, 0, -strlen('_connected'));
$direction = explode('_to_', $withoutSuffix, 2);
$sourceToken = $direction[0] ?? '';
$targetToken = $direction[1] ?? '';
$sourceSide = str_starts_with($sourceToken, 'root_') ? 'root' : (str_starts_with($sourceToken, 'frontend_') ? 'frontend' : null);
$targetSide = str_starts_with($targetToken, 'root_') ? 'root' : (str_starts_with($targetToken, 'frontend_') ? 'frontend' : null);
if ($sourceSide === null || $targetSide === null || $sourceSide === $targetSide) {
    $fail('Expected one Root endpoint and one Frontend endpoint');
}

$layerDir = $layerDirs[$prefix];
$isGlobal = str_contains($remainder, '_global_');
$relativeLayer = $isGlobal ? $layerDir . '/global_ecosystem/' . $globalDirs[$prefix] : $layerDir;
$sourceRelative = $sourceSide === 'root' ? $relativeLayer : 'frontend/' . $relativeLayer;
$targetRelative = $targetSide === 'root' ? $relativeLayer : 'frontend/' . $relativeLayer;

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
if ($repositoryRoot === null) { $fail('Repository root not found'); }

$sourceDirectory = $repositoryRoot . '/' . $sourceRelative;
$targetDirectory = $repositoryRoot . '/' . $targetRelative;
$sourceConnection = $sourceDirectory . '/' . $connectionName;
$targetConnection = $targetDirectory . '/' . $connectionName;
$requiredFiles = [$connectionName . '.py', $connectionName . '.php'];
$missing = [];
foreach ([$sourceDirectory, $targetDirectory, $sourceConnection, $targetConnection] as $path) {
    if (!is_dir($path)) { $missing[] = ltrim(substr($path, strlen($repositoryRoot)), '/'); }
}
foreach ([$sourceConnection, $targetConnection] as $folder) {
    foreach ($requiredFiles as $filename) {
        $path = $folder . '/' . $filename;
        if (!is_file($path)) { $missing[] = ltrim(substr($path, strlen($repositoryRoot)), '/'); }
    }
}
$result = [
    'status' => empty($missing) ? 'PASS' : 'FAIL',
    'connection' => $connectionName,
    'source' => $sourceRelative,
    'target' => $targetRelative,
    'verified_files' => $requiredFiles,
    'missing' => $missing
];
echo json_encode($result, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES) . PHP_EOL;
exit(empty($missing) ? 0 : 1);
