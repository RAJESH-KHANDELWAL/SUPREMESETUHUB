<?php
/** Frontend PHP -> Backend PHP connection plus retained global-test checks. */
$repositoryRoot = null;
$directory = __DIR__;
while (true) {
    if (is_dir($directory . '/backend') && is_dir($directory . '/frontend') && is_dir($directory . '/test')) {
        $repositoryRoot = $directory;
        break;
    }
    $parent = dirname($directory);
    if ($parent === $directory) { break; }
    $directory = $parent;
}
if ($repositoryRoot === null) {
    fwrite(STDERR, "Repository root not found." . PHP_EOL);
    exit(1);
}
$source = $repositoryRoot . '/frontend/php';
$target = $repositoryRoot . '/backend/php';
$testSource = $repositoryRoot . '/frontend/test/global_ecosystem/global_test_ecosystem';
$testTarget = $repositoryRoot . '/backend/test/global_ecosystem/global_test_ecosystem';
$required = [$source, $target, $testSource, $testTarget, $testSource . '/php', $testTarget . '/php'];
$missing = [];
foreach ($required as $path) {
    if (!is_dir($path)) { $missing[] = str_replace($repositoryRoot . '/', '', $path); }
}
$result = [
    'status' => empty($missing) ? 'PASS' : 'FAIL',
    'source' => 'frontend/php',
    'target' => 'backend/php',
    'global_test_source' => 'frontend/test/global_ecosystem/global_test_ecosystem',
    'global_test_target' => 'backend/test/global_ecosystem/global_test_ecosystem',
    'missing' => $missing
];
echo json_encode($result, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES) . PHP_EOL;
exit(empty($missing) ? 0 : 1);
