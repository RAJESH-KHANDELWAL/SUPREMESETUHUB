<?php
declare(strict_types=1);

/** Main Google Ecosystem CI orchestrator: Python suite + PHP suite, once each. */
function googleEcosystemMainFail(string $message, int $code = 2): never
{
    fwrite(STDERR, "GOOGLE ECOSYSTEM CI ERROR: {$message}\n");
    exit($code);
}

function googleEcosystemMainRun(array $command, string $cwd): int
{
    $process = proc_open($command, [0 => STDIN, 1 => STDOUT, 2 => STDERR], $pipes, $cwd);
    if (!is_resource($process)) {
        googleEcosystemMainFail('Unable to start: ' . implode(' ', $command));
    }
    return proc_close($process);
}

$repoRoot = null;
for ($candidate = __DIR__; ; $candidate = dirname($candidate)) {
    if (is_dir($candidate . '/backend/test') && is_dir($candidate . '/continuous_integration')) {
        $repoRoot = $candidate;
        break;
    }
    $parent = dirname($candidate);
    if ($parent === $candidate) {
        break;
    }
}
if ($repoRoot === null) {
    googleEcosystemMainFail('Repository root could not be resolved.');
}

$pythonRunner = __DIR__ . '/ci_google_ecosystem.py';
$phpRunner = __DIR__ . '/ci_google_ecosystem_php.php';
foreach ([$pythonRunner, $phpRunner] as $runner) {
    if (!is_file($runner)) {
        googleEcosystemMainFail('Required runner is missing: ' . $runner);
    }
}

$ecosystem = $argv[1] ?? 'all';
$allowed = ['core', 'api', 'engine', 'provider', 'storage', 'server', 'cloud', 'database', 'all'];
if (!in_array($ecosystem, $allowed, true)) {
    googleEcosystemMainFail(
        'Usage: php ci_google_ecosystem.php [core|api|engine|provider|storage|server|cloud|database|all]'
    );
}

$python = getenv('PYTHON') ?: (PHP_OS_FAMILY === 'Windows' ? 'python' : 'python3');
echo "GOOGLE ECOSYSTEM MAIN CI: Python suite\n";
$pythonExit = googleEcosystemMainRun([$python, $pythonRunner, $ecosystem], $repoRoot);
if ($pythonExit !== 0) {
    googleEcosystemMainFail('Python suite failed.', $pythonExit);
}

echo "GOOGLE ECOSYSTEM MAIN CI: PHP suite\n";
$phpExit = googleEcosystemMainRun([PHP_BINARY, $phpRunner, $ecosystem], $repoRoot);
if ($phpExit !== 0) {
    googleEcosystemMainFail('PHP suite failed.', $phpExit);
}

echo "GOOGLE ECOSYSTEM MAIN CI RESULT: PASS (Python + PHP)\n";
exit(0);
