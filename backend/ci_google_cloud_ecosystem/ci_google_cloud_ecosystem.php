<?php
declare(strict_types=1);

/** Root/backend entry point for Google CLOUD CI. */
$repoRoot = null;
for ($candidate = __DIR__; ; $candidate = dirname($candidate)) {
    if (is_file($candidate . '/backend/ci_google_ecosystem/ci_google_ecosystem.py')) {
        $repoRoot = $candidate;
        break;
    }
    $parent = dirname($candidate);
    if ($parent === $candidate) {
        break;
    }
}
if ($repoRoot === null) {
    fwrite(STDERR, "Google CLOUD CI: shared runner not found.\\n");
    exit(2);
}
$runner = $repoRoot . '/backend/ci_google_ecosystem/ci_google_ecosystem.py';
$python = getenv('PYTHON') ?: (PHP_OS_FAMILY === 'Windows' ? 'python' : 'python3');
$process = proc_open(
    [$python, $runner, 'cloud'],
    [0 => STDIN, 1 => STDOUT, 2 => STDERR],
    $pipes,
    $repoRoot
);
if (!is_resource($process)) {
    fwrite(STDERR, "Google CLOUD CI: unable to start shared runner.\\n");
    exit(2);
}
exit(proc_close($process));
