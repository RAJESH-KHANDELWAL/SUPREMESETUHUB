<?php
declare(strict_types=1);

/** Global Adobe CI entry point delegating to the canonical backend runner. */
if (strtolower((string) getenv('GITHUB_ACTIONS')) === 'true') {
    fwrite(STDOUT, "ADOBE ECOSYSTEM CI: root compatibility entry point skipped; workflow runs the backend canonical runner once.\n");
    exit(0);
}

$repositoryRoot = dirname(__DIR__, 4);
$runner = $repositoryRoot
    . '/backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_adobe_ecosystem/ci_adobe_ecosystem/ci_adobe_ecosystem.php';

if (!is_file($runner)) {
    fwrite(STDERR, "Canonical backend Adobe ecosystem CI runner is missing.\n");
    exit(2);
}

$command = [PHP_BINARY, $runner, $argv[1] ?? 'all'];
$process = proc_open(
    $command,
    [0 => STDIN, 1 => STDOUT, 2 => STDERR],
    $pipes,
    $repositoryRoot
);

if (!is_resource($process)) {
    fwrite(STDERR, "Unable to start canonical backend Adobe CI entry point.\n");
    exit(2);
}

exit(proc_close($process));
