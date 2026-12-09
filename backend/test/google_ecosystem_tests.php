<?php
declare(strict_types=1);

/** Unified PHP test entry point for the Google ecosystem regression suites. */
$allowed = ['core', 'api', 'engine', 'storage', 'server', 'cloud', 'database', 'all'];
$ecosystem = $argv[1] ?? 'all';
if (!in_array($ecosystem, $allowed, true)) {
    fwrite(STDERR, "Usage: php google_ecosystem_tests.php [core|api|engine|storage|server|cloud|database|all]\n");
    exit(2);
}
$repoRoot = null;
for ($candidate = __DIR__; ; $candidate = dirname($candidate)) {
    if (is_file($candidate . '/backend/ci/google_ecosystem_ci.py')) { $repoRoot = $candidate; break; }
    $parent = dirname($candidate);
    if ($parent === $candidate) break;
}
if ($repoRoot === null) { fwrite(STDERR, "Google ecosystem test runner not found.\n"); exit(2); }
$python = getenv('PYTHON') ?: (PHP_OS_FAMILY === 'Windows' ? 'python' : 'python3');
$process = proc_open([$python, $repoRoot . '/backend/ci/google_ecosystem_ci.py', $ecosystem], [0 => STDIN, 1 => STDOUT, 2 => STDERR], $pipes, $repoRoot);
if (!is_resource($process)) { fwrite(STDERR, "Unable to start Google ecosystem test runner.\n"); exit(2); }
exit(proc_close($process));
