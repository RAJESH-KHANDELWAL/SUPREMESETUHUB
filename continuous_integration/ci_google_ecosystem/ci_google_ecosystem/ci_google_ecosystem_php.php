<?php
declare(strict_types=1);

/** Root-level entry point for the canonical Google Ecosystem PHP test runner. */
$runner = dirname(__DIR__, 3)
    . '/backend/continuous_integration/ci_google_ecosystem/ci_google_ecosystem/ci_google_ecosystem_php.php';
if (!is_file($runner)) {
    fwrite(STDERR, "Backend Google Ecosystem PHP CI runner is missing.\n");
    exit(2);
}
$process = proc_open(
    [PHP_BINARY, $runner, $argv[1] ?? 'all'],
    [0 => STDIN, 1 => STDOUT, 2 => STDERR],
    $pipes,
    dirname(__DIR__, 3)
);
if (!is_resource($process)) {
    fwrite(STDERR, "Unable to start backend Google Ecosystem PHP CI runner.\n");
    exit(2);
}
exit(proc_close($process));
