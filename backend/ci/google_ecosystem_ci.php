<?php
declare(strict_types=1);

/** PHP entry point for the Google ecosystem regression runner. */
$runner = __DIR__ . '/google_ecosystem_ci.py';
if (!is_file($runner)) {
    fwrite(STDERR, "Google ecosystem CI runner is missing: {$runner}\n");
    exit(2);
}
$python = getenv('PYTHON') ?: (PHP_OS_FAMILY === 'Windows' ? 'python' : 'python3');
$ecosystem = $argv[1] ?? 'all';
$allowed = ['core', 'api', 'engine', 'storage', 'server', 'cloud', 'database', 'all'];
if (!in_array($ecosystem, $allowed, true)) {
    fwrite(STDERR, "Usage: php google_ecosystem_ci.php [core|api|engine|storage|server|cloud|database|all]\n");
    exit(2);
}
$command = [$python, $runner, $ecosystem];
$process = proc_open($command, [0 => STDIN, 1 => STDOUT, 2 => STDERR], $pipes, dirname(__DIR__));
if (!is_resource($process)) {
    fwrite(STDERR, "Unable to start Python regression runner.\n");
    exit(2);
}
exit(proc_close($process));
