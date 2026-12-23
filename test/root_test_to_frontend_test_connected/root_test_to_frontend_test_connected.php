<?php
/** Verify the Root <-> Frontend test-layer connection. */
$connectionName = basename(__DIR__);
$connections = array(
    'frontend_test_to_root_test_connected' => array('frontend', 'root'),
    'root_test_to_frontend_test_connected' => array('root', 'frontend')
);
if (!isset($connections[$connectionName])) {
    fwrite(STDERR, "FAIL: Unexpected connection folder name: " . $connectionName . PHP_EOL);
    exit(1);
}
list($sourceSide, $targetSide) = $connections[$connectionName];
$repositoryRoot = dirname(__DIR__, 2);
$sourceRelative = $sourceSide === 'root' ? 'test' : 'frontend/test';
$targetRelative = $targetSide === 'root' ? 'test' : 'frontend/test';
$sourceConnection = $repositoryRoot . '/' . $sourceRelative . '/' . $connectionName;
$targetConnection = $repositoryRoot . '/' . $targetRelative . '/' . $connectionName;
$requiredFiles = array($connectionName . '.php', $connectionName . '.py');
$missing = array();
foreach (array($repositoryRoot . '/' . $sourceRelative, $repositoryRoot . '/' . $targetRelative, $sourceConnection, $targetConnection) as $path) {
    if (!is_dir($path)) { $missing[] = ltrim(substr($path, strlen($repositoryRoot)), '/'); }
}
foreach (array($sourceConnection, $targetConnection) as $folder) {
    foreach ($requiredFiles as $filename) {
        if (!is_file($folder . '/' . $filename)) { $missing[] = ltrim(substr($folder . '/' . $filename, strlen($repositoryRoot)), '/'); }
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
