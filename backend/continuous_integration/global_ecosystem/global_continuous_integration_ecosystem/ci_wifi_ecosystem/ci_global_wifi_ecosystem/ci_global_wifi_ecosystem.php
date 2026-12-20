<?php
declare(strict_types=1);
/** Backend entry point for the global WiFi ecosystem CI package. */
$runner = dirname(__DIR__) . '/ci_wifi_ecosystem.php';
if (!is_file($runner)) {
    fwrite(STDERR, "Parent WiFi CI runner is missing.\n");
    exit(2);
}
$command = [PHP_BINARY, $runner, $argv[1] ?? 'all'];
$process = proc_open($command, [0 => STDIN, 1 => STDOUT, 2 => STDERR], $pipes, dirname(__DIR__, 5));
if (!is_resource($process)) {
    fwrite(STDERR, "Unable to start parent WiFi CI runner.\n");
    exit(2);
}
exit(proc_close($process));
