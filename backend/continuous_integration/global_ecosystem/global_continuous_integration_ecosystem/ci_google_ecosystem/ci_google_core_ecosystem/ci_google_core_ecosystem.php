<?php
declare(strict_types=1);

/**
 * Combined Google Core CI entry point.
 * Runs the Python regression suite, then PHP syntax validation.
 * Mirrored at ci_google_core_ecosystem/ and backend/ci_google_core_ecosystem/.
 */

function fail(string $message, int $code = 2): void
{
    fwrite(STDERR, "GOOGLE CORE CI ERROR: {$message}\n");
    exit($code);
}

function runCommand(array $command, string $cwd): int
{
    $process = proc_open(
        $command,
        [
            0 => STDIN,
            1 => STDOUT,
            2 => STDERR,
        ],
        $pipes,
        $cwd
    );

    if (!is_resource($process)) {
        fail('Could not start command: ' . implode(' ', $command));
    }

    return proc_close($process);
}

$start = __DIR__;
$repoRoot = null;
for ($candidate = $start; ; $candidate = dirname($candidate)) {
    if (is_file($candidate . DIRECTORY_SEPARATOR . 'backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem/manager.py')) {
        $repoRoot = $candidate;
        break;
    }
    $parent = dirname($candidate);
    if ($parent === $candidate) {
        break;
    }
}

if ($repoRoot === null) {
    fail('Repository root not found (backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem/manager.py missing).');
}

$pythonRunner = __DIR__ . DIRECTORY_SEPARATOR . 'ci_google_core_ecosystem.py';
if (!is_file($pythonRunner)) {
    fail('Python CI runner is missing: ' . $pythonRunner);
}

$python = getenv('PYTHON') ?: (PHP_OS_FAMILY === 'Windows' ? 'python' : 'python3');
echo "GOOGLE CORE CI: Python regression suite\n";
$pythonExit = runCommand([$python, $pythonRunner], $repoRoot);
if ($pythonExit !== 0) {
    fail('Python regression suite failed.', $pythonExit);
}
echo "PYTHON GOOGLE CORE TESTS: PASS\n";

$scanRoots = [
    $repoRoot . '/backend/php/global_ecosystem/global_php_ecosystem/google_php_ecosystem',
    $repoRoot . '/backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem',
    $repoRoot . '/backend/global_ecosystem/google_ecosystem',
];

$phpFiles = [];
foreach ($scanRoots as $scanRoot) {
    if (!is_dir($scanRoot)) {
        fail('Required PHP scan directory is missing: ' . $scanRoot);
    }

    $iterator = new RecursiveIteratorIterator(
        new RecursiveDirectoryIterator($scanRoot, FilesystemIterator::SKIP_DOTS)
    );

    foreach ($iterator as $fileInfo) {
        if ($fileInfo->isFile() && strtolower($fileInfo->getExtension()) === 'php') {
            $phpFiles[] = $fileInfo->getPathname();
        }
    }
}

sort($phpFiles, SORT_STRING);
if ($phpFiles === []) {
    echo "PHP SYNTAX CHECK: No PHP files found in the Google Core scan roots.\n";
} else {
    echo 'PHP SYNTAX CHECK: ' . count($phpFiles) . " file(s)\n";
    foreach ($phpFiles as $file) {
        $exitCode = runCommand([PHP_BINARY, '-l', $file], $repoRoot);
        if ($exitCode !== 0) {
            fail('PHP syntax check failed: ' . $file, $exitCode);
        }
    }
}

echo "GOOGLE CORE CI RESULT: PASS (Python tests + PHP syntax)\n";
exit(0);
