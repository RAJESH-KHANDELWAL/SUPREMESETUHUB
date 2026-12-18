<?php
declare(strict_types=1);
/** Repository-root PHP entry point for Backend Global Foundation Ecosystem CI. */
$root = dirname(__DIR__, 5);
$runner = $root . '/backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_foundation_ecosystem/ci_global_foundation_ecosystem/ci_global_foundation_ecosystem.php';
if (!is_file($runner)) {
    fwrite(STDERR, "Backend Global Foundation Ecosystem CI runner is missing.\n");
    exit(2);
}
$command = [PHP_BINARY, $runner];
$process = proc_open($command, [0 => STDIN, 1 => STDOUT, 2 => STDERR], $pipes, $root);
if (!is_resource($process)) {
    fwrite(STDERR, "Unable to start Backend Global Foundation Ecosystem CI runner.\n");
    exit(2);
}
exit(proc_close($process));
