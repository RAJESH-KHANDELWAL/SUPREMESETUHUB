<?php
declare(strict_types=1);

/** Global CI entry point delegating to the maintained backend Google CI runner. */
$repositoryRoot = dirname(__DIR__, 4);
$runner = $repositoryRoot . '/backend/ci_google_ecosystem/ci_google_ecosystem.php';

if (!is_file($runner)) {
    fwrite(STDERR, "Backend Google ecosystem CI runner is missing.\n");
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
    fwrite(STDERR, "Unable to start backend Google ecosystem CI entry point.\n");
    exit(2);
}

exit(proc_close($process));
