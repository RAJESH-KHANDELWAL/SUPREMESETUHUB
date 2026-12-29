<?php
/** Structural connection check; does not synchronize or execute workflows. */
$root = __DIR__;
while (!(is_dir($root . '/backend') && is_dir($root . '/frontend'))) {
    $parent = dirname($root);
    if ($parent === $root) { fwrite(STDERR, "Repository root not found" . PHP_EOL); exit(1); }
    $root = $parent;
}
$source = "frontend/workflow/global_ecosystem/global_workflow_ecosystem";
$target = "backend/workflow/global_ecosystem/global_workflow_ecosystem";
$missing = [];
foreach ([$source, $target] as $path) {
    if (!is_dir($root . '/' . $path)) $missing[] = $path;
}
$result = ['status' => count($missing) === 0 ? 'PASS' : 'FAIL', 'source' => $source, 'target' => $target, 'missing' => $missing];
echo json_encode($result, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES) . PHP_EOL;
exit($result['status'] === 'PASS' ? 0 : 1);
