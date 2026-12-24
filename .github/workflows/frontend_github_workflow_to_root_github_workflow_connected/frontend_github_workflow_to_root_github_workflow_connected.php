<?php
/** frontend .github/workflow -> root .github/workflow structural connection check. */

$repositoryRoot = dirname(__DIR__, 3);
$directories = [
    'root' => $repositoryRoot . DIRECTORY_SEPARATOR . '.github' . DIRECTORY_SEPARATOR . 'workflow',
    'backend' => $repositoryRoot . DIRECTORY_SEPARATOR . 'backend' . DIRECTORY_SEPARATOR . '.github' . DIRECTORY_SEPARATOR . 'workflow',
    'frontend' => $repositoryRoot . DIRECTORY_SEPARATOR . 'frontend' . DIRECTORY_SEPARATOR . '.github' . DIRECTORY_SEPARATOR . 'workflow',
];
$source = $directories['frontend'];
$target = $directories['root'];
$checks = [
    'source_workflow_directory_exists' => is_dir($source),
    'target_workflow_directory_exists' => is_dir($target),
];
$connected = !in_array(false, $checks, true);
$report = [
    'name' => 'FRONTEND_GITHUB_WORKFLOWS_TO_ROOT_GITHUB_WORKFLOWS',
    'source' => str_replace($repositoryRoot . DIRECTORY_SEPARATOR, '', $source),
    'target' => str_replace($repositoryRoot . DIRECTORY_SEPARATOR, '', $target),
    'checks' => $checks,
    'connected' => $connected,
    'status' => $connected ? 'PASS' : 'FAIL',
];
echo json_encode($report, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES) . PHP_EOL;
exit($connected ? 0 : 1);
