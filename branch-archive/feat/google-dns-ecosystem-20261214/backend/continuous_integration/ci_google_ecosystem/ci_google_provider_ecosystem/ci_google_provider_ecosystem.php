<?php
declare(strict_types=1);

/** Canonical PHP entry point for Google official provider-data CI. */
$runner = __DIR__ . '/ci_google_provider_ecosystem.py';
if (!is_file($runner)) {
    fwrite(STDERR, "Google Provider Ecosystem CI runner is missing.\n");
    exit(2);
}
$args = array_slice($argv, 1);
foreach ($args as $arg) {
    if ($arg !== '--live') {
        fwrite(STDERR, "Usage: php ci_google_provider_ecosystem.php [--live]\n");
        exit(2);
    }
}
$python = getenv('PYTHON') ?: (PHP_OS_FAMILY === 'Windows' ? 'python' : 'python3');
$command = [$python, $runner, ...$args];
$process = proc_open($command, [0 => STDIN, 1 => STDOUT, 2 => STDERR], $pipes, dirname(__DIR__));
if (!is_resource($process)) {
    fwrite(STDERR, "Unable to start Google Provider Ecosystem Python runner.\n");
    exit(2);
}
exit(proc_close($process));
