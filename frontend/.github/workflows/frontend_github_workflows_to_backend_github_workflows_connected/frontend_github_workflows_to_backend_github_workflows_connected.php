<?php
/**
 * frontend .github/workflows -> backend .github/workflows structural connection check.
 */
function frontend_github_workflows_to_backend_github_workflows_connected(): array {
    $repositoryRoot = dirname(__DIR__, 4);
    $source = $repositoryRoot.'/frontend/.github/workflows';
    $target = $repositoryRoot.'/backend/.github/workflows';
    $checks = [
        'source_workflows_directory_exists' => is_dir($source),
        'target_workflows_directory_exists' => is_dir($target),
    ];
    $connected = !in_array(false, $checks, true);
    return [
        'name' => 'FRONTEND_GITHUB_WORKFLOWS_TO_BACKEND_GITHUB_WORKFLOWS',
        'source' => 'frontend/.github/workflows',
        'target' => 'backend/.github/workflows',
        'checks' => $checks,
        'connected' => $connected,
        'status' => $connected ? 'PASS' : 'FAIL',
    ];
}
