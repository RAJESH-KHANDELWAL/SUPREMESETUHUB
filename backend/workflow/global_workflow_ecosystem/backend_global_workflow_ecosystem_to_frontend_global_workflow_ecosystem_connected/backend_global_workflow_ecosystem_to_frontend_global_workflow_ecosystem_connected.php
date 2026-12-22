<?php
/** Structural check for backend -> frontend; does not synchronize or execute workflows. */
$root = __DIR__;
while (!(is_dir($root . '/backend') && is_dir($root . '/frontend'))) {
    $parent = dirname($root);
    if ($parent === $root) { fwrite(STDERR, "Repository root not found" . PHP_EOL); exit(1); }
    $root = $parent;
}
$source = $root . '/' . "backend/workflow/global_workflow_ecosystem";
$target = $root . '/' . "frontend/workflow/global_workflow_ecosystem";
$missing = [];
foreach ([$source, $target] as $path) { if (!is_dir($path)) $missing[] = substr($path, strlen($root) + 1); }
if ($missing !== []) { fwrite(STDERR, "Global workflow ecosystem connection check failed; missing: " . implode(', ', $missing) . PHP_EOL); exit(1); }
echo "Global workflow ecosystem connection exists: backend -> frontend" . PHP_EOL;
