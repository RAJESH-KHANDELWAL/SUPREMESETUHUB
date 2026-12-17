<?php
declare(strict_types=1);

/** Global CI entry point delegating to the canonical backend Google CI runner. */
$repositoryRoot = dirname(__DIR__, 5);
$runner = $repositoryRoot
    . '/backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_ecosystem/ci_google_ecosystem.php';

if (!is_file($runner)) {
    fwrite(STDERR, "Canonical backend Google ecosystem CI runner is missing.\n");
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
    fwrite(STDERR, "Unable to start canonical backend Google CI entry point.\n");
    exit(2);
}

exit(proc_close($process));
