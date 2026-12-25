<?php
/** frontend global workflow ecosystem -> backend global workflow ecosystem structural connection check. */

$repositoryRoot = null;
$current = __DIR__;
while (true) {
    if (is_dir($current . '/.github/workflow/global_ecosystem/global_workflow_ecosystem') && is_dir($current . '/backend/.github/workflow/global_ecosystem/global_workflow_ecosystem') && is_dir($current . '/frontend/.github/workflow/global_ecosystem/global_workflow_ecosystem')) {
        $repositoryRoot = $current;
        break;
    }
    $parent = dirname($current);
    if ($parent === $current) break;
    $current = $parent;
}
if ($repositoryRoot === null) {
    fwrite(STDERR, "Repository root with root, backend, and frontend global workflow ecosystem directories was not found\\n");
    exit(1);
}
$directories = [
    'root' => $repositoryRoot . '/.github/workflow/global_ecosystem/global_workflow_ecosystem',
    'backend' => $repositoryRoot . '/backend/.github/workflow/global_ecosystem/global_workflow_ecosystem',
    'frontend' => $repositoryRoot . '/frontend/.github/workflow/global_ecosystem/global_workflow_ecosystem',
];
$source = $directories['frontend'];
$target = $directories['backend'];
$checks = [
    'source_global_workflow_ecosystem_exists' => is_dir($source),
    'target_global_workflow_ecosystem_exists' => is_dir($target),
];
$connected = !in_array(false, $checks, true);
$report = [
    'name' => 'FRONTEND_GLOBAL_WORKFLOW_ECOSYSTEM_TO_BACKEND_GLOBAL_WORKFLOW_ECOSYSTEM',
    'source' => str_replace($repositoryRoot . '/', '', $source),
    'target' => str_replace($repositoryRoot . '/', '', $target),
    'checks' => $checks,
    'connected' => $connected,
    'status' => $connected ? 'PASS' : 'FAIL',
];
echo json_encode($report, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES) . PHP_EOL;
exit($connected ? 0 : 1);
