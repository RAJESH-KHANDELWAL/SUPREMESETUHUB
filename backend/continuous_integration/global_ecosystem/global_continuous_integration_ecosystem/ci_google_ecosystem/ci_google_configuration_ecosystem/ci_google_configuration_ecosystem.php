<?php
declare(strict_types=1);
/** Backend entry point for Google configuration ecosystem CI. */
$backend = dirname(__DIR__, 5);
$root = dirname($backend);
$runner = $backend . '/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_ecosystem/ci_google_ecosystem.php';
if (!is_file($runner)) {
    fwrite(STDERR, "Canonical backend Google CI runner is missing.\n");
    exit(2);
}
$process = proc_open([PHP_BINARY, $runner, 'configuration'], [0 => STDIN, 1 => STDOUT, 2 => STDERR], $pipes, $root);
if (!is_resource($process)) {
    fwrite(STDERR, "Unable to start canonical Google CI runner.\n");
    exit(2);
}
exit(proc_close($process));
