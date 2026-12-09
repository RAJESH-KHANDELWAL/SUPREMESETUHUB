<?php
declare(strict_types=1);

/** Root/backend mirror entry point for Google DATABASE CI. */
$repoRoot = null;
for ($candidate = __DIR__; ; $candidate = dirname($candidate)) {
    if (is_file($candidate . '/backend/ci/google_ecosystem_ci.py')) {
        $repoRoot = $candidate;
        break;
    }
    $parent = dirname($candidate);
    if ($parent === $candidate) break;
}
if ($repoRoot === null) {
    fwrite(STDERR, "Google DATABASE CI: repository root/shared runner not found.\n");
    exit(2);
}
$python = getenv('PYTHON') ?: (PHP_OS_FAMILY === 'Windows' ? 'python' : 'python3');
$runner = $repoRoot . '/backend/ci/google_ecosystem_ci.py';
$process = proc_open([$python, $runner, 'database'], [0 => STDIN, 1 => STDOUT, 2 => STDERR], $pipes, $repoRoot);
if (!is_resource($process)) {
    fwrite(STDERR, "Google DATABASE CI: unable to start Python runner.\n");
    exit(2);
}
exit(proc_close($process));
