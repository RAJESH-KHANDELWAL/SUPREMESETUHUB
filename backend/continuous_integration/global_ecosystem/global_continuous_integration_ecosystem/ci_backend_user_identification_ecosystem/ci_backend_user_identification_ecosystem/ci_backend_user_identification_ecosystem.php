<?php
declare(strict_types=1);

/** Canonical nested PHP entry point for Backend User Identification CI. */
$root = __DIR__;
while (!is_file($root . '/backend/authentication/__init__.py') && dirname($root) !== $root) {
    $root = dirname($root);
}
if (!is_file($root . '/backend/authentication/__init__.py')) {
    fwrite(STDERR, "Repository root not found (backend/authentication/__init__.py).\n");
    exit(2);
}
$runner = $root . '/backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_user_identification_ecosystem/ci_backend_user_identification_ecosystem.php';
if (!is_file($runner)) {
    fwrite(STDERR, "Compatibility PHP CI launcher is missing.\n");
    exit(2);
}
$process = proc_open([PHP_BINARY, $runner], [0 => STDIN, 1 => STDOUT, 2 => STDERR], $pipes, $root);
if (!is_resource($process)) {
    fwrite(STDERR, "Unable to start the compatibility PHP CI launcher.\n");
    exit(2);
}
exit(proc_close($process));
