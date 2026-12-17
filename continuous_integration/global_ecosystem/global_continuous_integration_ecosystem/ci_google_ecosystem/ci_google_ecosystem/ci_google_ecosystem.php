<?php
declare(strict_types=1);

/** Repository entry point for the mirrored Google ecosystem CI runner. */
$repoRoot = dirname(__DIR__, 5);
$runner = $repoRoot
    . '/backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem'
    . '/ci_google_ecosystem/ci_google_ecosystem/ci_google_ecosystem.php';

if (!is_file($runner)) {
    fwrite(STDERR, "Backend Google ecosystem CI runner is missing: {$runner}\n");
    exit(2);
}

$command = [PHP_BINARY, $runner, $argv[1] ?? 'all'];
$process = proc_open($command, [0 => STDIN, 1 => STDOUT, 2 => STDERR], $pipes, $repoRoot);
if (!is_resource($process)) {
    fwrite(STDERR, "Unable to start backend Google ecosystem CI runner.\n");
    exit(2);
}

exit(proc_close($process));
