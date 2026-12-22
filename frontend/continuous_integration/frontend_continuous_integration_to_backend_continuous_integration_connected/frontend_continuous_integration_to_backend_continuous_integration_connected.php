<?php
/** Structural directory check: frontend/continuous_integration -> backend/continuous_integration. */
$directory = __DIR__;
$root = null;
while (true) {
    if (is_dir($directory . '/continuous_integration') && is_dir($directory . '/backend') && is_dir($directory . '/frontend')) { $root = $directory; break; }
    $parent = dirname($directory);
    if ($parent === $directory) { break; }
    $directory = $parent;
}
if ($root === null) { fwrite(STDERR, "FAIL: repository root not found\n"); exit(1); }
$source = $root . '/' . 'frontend/continuous_integration';
$target = $root . '/' . 'backend/continuous_integration';
$missing = [];
foreach ([$source, $target] as $path) { if (!is_dir($path)) { $missing[] = substr($path, strlen($root) + 1); } }
$result = ['status' => empty($missing) ? 'PASS' : 'FAIL', 'source' => 'frontend/continuous_integration', 'target' => 'backend/continuous_integration', 'missing' => $missing];
echo json_encode($result, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES) . PHP_EOL;
exit(empty($missing) ? 0 : 1);
