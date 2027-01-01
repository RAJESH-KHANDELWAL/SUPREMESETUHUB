<?php
declare(strict_types=1);

/** Repository-root compatibility entry point for the canonical backend Google DATABASE CI runner. */
$repoRoot = dirname(__DIR__, 5);
$runner = $repoRoot . '/backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_database_ecosystem/ci_google_database_ecosystem.php';
if (!is_file($runner)) {
    fwrite(STDERR, "Backend Google DATABASE CI runner is missing.\n");
    exit(2);
}
// The paired workflow runs the backend suite in its own step.
if (strtolower((string) getenv('GITHUB_ACTIONS')) === 'true' && count($argv) === 1) {
    require $repoRoot.'/test/global_ecosystem/global_test_ecosystem/test_google_ecosystem/test_google_database_ecosystem/test_google_database_ecosystem.php';
    echo "Verified Google database Root contract and backend runner path.", PHP_EOL;
    exit(0);
}
$command = array_merge([PHP_BINARY, $runner], array_slice($argv, 1));
$process = proc_open($command, [0 => STDIN, 1 => STDOUT, 2 => STDERR], $pipes, $repoRoot);
if (!is_resource($process)) {
    fwrite(STDERR, "Unable to start backend Google DATABASE CI runner.\n");
    exit(2);
}
exit(proc_close($process));
