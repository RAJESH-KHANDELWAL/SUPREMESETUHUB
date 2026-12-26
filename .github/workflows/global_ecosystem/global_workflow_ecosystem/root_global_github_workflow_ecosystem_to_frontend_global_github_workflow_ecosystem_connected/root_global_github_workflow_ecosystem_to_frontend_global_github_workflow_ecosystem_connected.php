<?php
/** root global_github_workflow_ecosystem -> frontend global_github_workflow_ecosystem structural connection check. */

$repositoryRoot = null;
$current = __DIR__;
while (true) {
    if (is_dir($current . '/.github/workflows/global_ecosystem/global_github_workflow_ecosystem') && is_dir($current . '/frontend/.github/workflows/global_ecosystem/global_github_workflow_ecosystem')) {
        $repositoryRoot = $current;
        break;
    }
    $parent = dirname($current);
    if ($parent === $current) {
        break;
    }
    $current = $parent;
}
if ($repositoryRoot === null) {
    fwrite(STDERR, "Repository root with root and frontend global_github_workflow_ecosystem directories was not found\n");
    exit(1);
}
$directories = [
    'root' => $repositoryRoot . '/.github/workflows/global_ecosystem/global_github_workflow_ecosystem',
    'backend' => $repositoryRoot . '/frontend/.github/workflows/global_ecosystem/global_github_workflow_ecosystem',
    'frontend' => $repositoryRoot . '/frontend/.github/workflows/global_ecosystem/global_github_workflow_ecosystem',
];
$source = $directories['root'];
$target = $directories['frontend'];
$checks = [
    'source_global_github_workflow_ecosystem_exists' => is_dir($source),
    'target_global_github_workflow_ecosystem_exists' => is_dir($target),
];
$connected = !in_array(false, $checks, true);
$report = [
    'name' => 'ROOT_GLOBAL_GITHUB_WORKFLOW_ECOSYSTEM_TO_FRONTEND_GLOBAL_GITHUB_WORKFLOW_ECOSYSTEM',
    'source' => str_replace($repositoryRoot . '/', '', $source),
    'target' => str_replace($repositoryRoot . '/', '', $target),
    'checks' => $checks,
    'connected' => $connected,
    'status' => $connected ? 'PASS' : 'FAIL',
];
echo json_encode($report, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES) . PHP_EOL;
exit($connected ? 0 : 1);
