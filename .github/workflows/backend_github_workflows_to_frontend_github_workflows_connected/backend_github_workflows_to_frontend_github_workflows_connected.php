<?php
/**
 * backend .github/workflows -> frontend .github/workflows structural connection check.
 */
function backend_github_workflows_to_frontend_github_workflows_connected(): array {
    $repositoryRoot = dirname(__DIR__, 3);
    $source = $repositoryRoot.'/backend/.github/workflows';
    $target = $repositoryRoot.'/frontend/.github/workflows';
    $checks = [
        'source_workflows_directory_exists' => is_dir($source),
        'target_workflows_directory_exists' => is_dir($target),
    ];
    $connected = !in_array(false, $checks, true);
    return [
        'name' => 'BACKEND_GITHUB_WORKFLOWS_TO_FRONTEND_GITHUB_WORKFLOWS',
        'source' => 'backend/.github/workflows',
        'target' => 'frontend/.github/workflows',
        'checks' => $checks,
        'connected' => $connected,
        'status' => $connected ? 'PASS' : 'FAIL',
    ];
}
