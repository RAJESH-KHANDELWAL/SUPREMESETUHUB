<?php
declare(strict_types=1);
/** Mirrored entry point delegating to the canonical backend Foundation CI runner. */
$root = null;
for ($candidate = __DIR__; ; $candidate = dirname($candidate)) {
    if (is_file($candidate . '/backend/foundation/manager.php')) { $root = $candidate; break; }
    if (dirname($candidate) === $candidate) break;
}
$runner = $root === null ? null : $root . '/backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_foundation/ci_backend_foundation/ci_backend_foundation.php';
if ($runner === null || !is_file($runner)) {
    fwrite(STDERR, "Canonical Backend Foundation Ecosystem CI runner is missing.\n");
    exit(2);
}
$process = proc_open([PHP_BINARY, $runner, $argv[1] ?? 'all'], [0 => STDIN, 1 => STDOUT, 2 => STDERR], $pipes, $root);
if (!is_resource($process)) {
    fwrite(STDERR, "Unable to start canonical Backend Foundation PHP CI runner.\n");
    exit(2);
}
exit(proc_close($process));
