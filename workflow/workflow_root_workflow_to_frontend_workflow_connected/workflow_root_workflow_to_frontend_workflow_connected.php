<?php
/* Structural directory check: root -> frontend; no execution or synchronization. */
$root = __DIR__;
while (!(is_dir($root . '/backend') && is_dir($root . '/frontend'))) {
    $parent = dirname($root);
    if ($parent === $root) { fwrite(STDERR, "Repository root not found\n"); exit(1); }
    $root = $parent;
}
$missing = [];
foreach (["frontend"] as $name) { if (!is_dir($root . '/' . $name)) $missing[] = $name; }
if ($missing) { fwrite(STDERR, "Missing workflow endpoint(s): " . implode(', ', $missing) . "\n"); exit(1); }
echo "Workflow directory connection exists: root -> frontend" . PHP_EOL;
