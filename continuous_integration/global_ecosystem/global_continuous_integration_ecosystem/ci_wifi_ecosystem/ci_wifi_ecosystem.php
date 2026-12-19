<?php
declare(strict_types=1);
/** Repository-root PHP entry point for WiFi ecosystem CI. */
$runner = dirname(__DIR__, 4) . '/backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_wifi_ecosystem/ci_wifi_ecosystem.php';
if (!is_file($runner)) {
    fwrite(STDERR, "Backend WiFi CI runner is missing.\n");
    exit(2);
}
$command = [PHP_BINARY, $runner, $argv[1] ?? 'all'];
$process = proc_open($command, [0 => STDIN, 1 => STDOUT, 2 => STDERR], $pipes, dirname(__DIR__, 4));
if (!is_resource($process)) {
    fwrite(STDERR, "Unable to start backend WiFi CI entry point.\n");
    exit(2);
}
exit(proc_close($process));
