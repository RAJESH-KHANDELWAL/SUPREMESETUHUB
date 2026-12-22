<?php
/** backend .github/workflows -> frontend .github/workflows structural connection check. */

$repositoryRoot = dirname(__DIR__, 3);
$directories = [
    'root' => $repositoryRoot . DIRECTORY_SEPARATOR . '.github' . DIRECTORY_SEPARATOR . 'workflows',
    'backend' => $repositoryRoot . DIRECTORY_SEPARATOR . 'backend' . DIRECTORY_SEPARATOR . '.github' . DIRECTORY_SEPARATOR . 'workflows',
    'frontend' => $repositoryRoot . DIRECTORY_SEPARATOR . 'frontend' . DIRECTORY_SEPARATOR . '.github' . DIRECTORY_SEPARATOR . 'workflows',
];
$source = $directories['backend'];
$target = $directories['frontend'];
$checks = [
    'source_workflows_directory_exists' => is_dir($source),
    'target_workflows_directory_exists' => is_dir($target),
];
$connected = !in_array(false, $checks, true);
$report = [
    'name' => 'BACKEND_GITHUB_WORKFLOWS_TO_FRONTEND_GITHUB_WORKFLOWS',
    'source' => str_replace($repositoryRoot . DIRECTORY_SEPARATOR, '', $source),
    'target' => str_replace($repositoryRoot . DIRECTORY_SEPARATOR, '', $target),
    'checks' => $checks,
    'connected' => $connected,
    'status' => $connected ? 'PASS' : 'FAIL',
];
echo json_encode($report, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES) . PHP_EOL;
exit($connected ? 0 : 1);
