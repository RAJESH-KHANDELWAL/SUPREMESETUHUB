<?php
declare(strict_types=1);

/** integration category entry point; executes the shared User Identification CI suite. */
$root = __DIR__;
while (!is_file($root . '/backend/authentication/__init__.py') && dirname($root) !== $root) {
    $root = dirname($root);
}
if (!is_file($root . '/backend/authentication/__init__.py')) {
    fwrite(STDERR, "Repository root not found (backend/authentication/__init__.py).\n");
    exit(2);
}
$python = getenv('PYTHON') ?: (PHP_OS_FAMILY === 'Windows' ? 'python' : 'python3');
$runner = __DIR__ . '/ci_backend_user_identification_integration_ecosystem.py';
if (!is_file($runner)) {
    fwrite(STDERR, "integration category Python CI runner is missing.\n");
    exit(2);
}
$process = proc_open([$python, $runner], [0 => STDIN, 1 => STDOUT, 2 => STDERR], $pipes, $root);
if (!is_resource($process)) {
    fwrite(STDERR, "Unable to start integration category CI runner.\n");
    exit(2);
}
exit(proc_close($process));
