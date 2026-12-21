<?php
declare(strict_types=1);
$runner = __DIR__ . '/ci_adobe_provider_ecosystem.py';
if (!is_file($runner)) {
    fwrite(STDERR, "Adobe Provider Ecosystem Python runner is missing.\n");
    exit(2);
}
$python = getenv('PYTHON') ?: (PHP_OS_FAMILY === 'Windows' ? 'python' : 'python3');
$repositoryRoot = dirname(__DIR__, 6);
$process = proc_open([$python, $runner], [0 => STDIN, 1 => STDOUT, 2 => STDERR], $pipes, $repositoryRoot);
if (!is_resource($process)) {
    fwrite(STDERR, "Unable to start Adobe Provider Ecosystem CI runner.\n");
    exit(2);
}
exit(proc_close($process));
