<?php
/**
 * root .github/workflows -> backend .github/workflows structural connection check.
 */
function root_github_workflows_to_backend_github_workflows_connected(): array {
    $repositoryRoot = dirname(__DIR__, 4);
    $source = $repositoryRoot.'/.github/workflows';
    $target = $repositoryRoot.'/backend/.github/workflows';
    $checks = [
        'source_workflows_directory_exists' => is_dir($source),
        'target_workflows_directory_exists' => is_dir($target),
    ];
    $connected = !in_array(false, $checks, true);
    return [
        'name' => 'ROOT_GITHUB_WORKFLOWS_TO_BACKEND_GITHUB_WORKFLOWS',
        'source' => '.github/workflows',
        'target' => 'backend/.github/workflows',
        'checks' => $checks,
        'connected' => $connected,
        'status' => $connected ? 'PASS' : 'FAIL',
    ];
}
