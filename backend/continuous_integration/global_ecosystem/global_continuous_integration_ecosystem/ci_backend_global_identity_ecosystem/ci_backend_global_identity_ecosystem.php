<?php
declare(strict_types=1);

/** PHP launcher for the Backend Global Identity Python CI suite. */
$root = __DIR__;
while (!is_file($root . '/backend/identity/manager.py') && dirname($root) !== $root) {
    $root = dirname($root);
}
if (!is_file($root . '/backend/identity/manager.py')) {
    fwrite(STDERR, "Repository root not found (backend/identity/manager.py).\n");
    exit(2);
}

$python = getenv('PYTHON') ?: (PHP_OS_FAMILY === 'Windows' ? 'python' : 'python3');
$runner = $root . '/backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_global_identity_ecosystem/ci_backend_global_identity_ecosystem.py';
if (!is_file($runner)) {
    fwrite(STDERR, "Backend Global Identity Python CI runner is missing.\n");
    exit(2);
}

$process = proc_open([$python, $runner], [0 => STDIN, 1 => STDOUT, 2 => STDERR], $pipes, $root);
if (!is_resource($process)) {
    fwrite(STDERR, "Unable to start the Backend Global Identity Python CI runner.\n");
    exit(2);
}
exit(proc_close($process));
