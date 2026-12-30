<?php
declare(strict_types=1);

/** PHP launcher for the canonical Python-backed User Identification test suite. */
$root = __DIR__;
while (!is_file($root . '/backend/authentication/__init__.py') && dirname($root) !== $root) {
    $root = dirname($root);
}
if (!is_file($root . '/backend/authentication/__init__.py')) {
    fwrite(STDERR, "Repository root not found (backend/authentication/__init__.py).\n");
    exit(2);
}
$python = getenv('PYTHON') ?: (PHP_OS_FAMILY === 'Windows' ? 'python' : 'python3');
$runner = $root . '/backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_user_identification_ecosystem/ci_backend_user_identification_ecosystem.py';
if (!is_file($runner)) {
    fwrite(STDERR, "Canonical User Identification Python CI runner is missing.\n");
    exit(2);
}
$process = proc_open([$python, $runner], [0 => STDIN, 1 => STDOUT, 2 => STDERR], $pipes, $root);
if (!is_resource($process)) {
    fwrite(STDERR, "Unable to start the User Identification Python CI runner.\n");
    exit(2);
}
exit(proc_close($process));
