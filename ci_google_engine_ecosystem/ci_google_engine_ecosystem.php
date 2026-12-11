<?php
declare(strict_types=1);

/** GLOBAL ENGINE CI entry point: Python regression suite + recursive PHP syntax validation. */

function fail(string $message, int $code = 2): void
{
    fwrite(STDERR, "GOOGLE ENGINE CI ERROR: {$message}\n");
    exit($code);
}

function runCommand(array $command, string $cwd): int
{
    $process = proc_open($command, [0 => STDIN, 1 => STDOUT, 2 => STDERR], $pipes, $cwd);
    if (!is_resource($process)) {
        fail('Could not start command: ' . implode(' ', $command));
    }
    return proc_close($process);
}

$repoRoot = null;
for ($candidate = __DIR__; ; $candidate = dirname($candidate)) {
    if (is_file($candidate . '/backend/engine/global_ecosystem/global_engine_ecosystem/catalog.py')) {
        $repoRoot = $candidate;
        break;
    }
    $parent = dirname($candidate);
    if ($parent === $candidate) break;
}
if ($repoRoot === null) fail('Repository root or GLOBAL ENGINE catalog.py is missing.');

$runner = __DIR__ . '/ci_google_engine_ecosystem.py';
if (!is_file($runner)) fail('Python CI runner is missing: ' . $runner);
$python = getenv('PYTHON') ?: (PHP_OS_FAMILY === 'Windows' ? 'python' : 'python3');
echo "GOOGLE ENGINE CI: Python regression suite\n";
$pythonExit = runCommand([$python, $runner], $repoRoot);
if ($pythonExit !== 0) fail('Python regression suite failed.', $pythonExit);

$contractTest = $repoRoot . '/backend/test/global_ecosystem/global_test_ecosystem/php/global_ecosystem/global_php_ecosystem/test_google_engine_ecosystem.php';
if (!is_file($contractTest)) fail('Google ENGINE PHP contract test is missing: ' . $contractTest);
echo "GOOGLE ENGINE CI: PHP regression contract\\n";
$contractExit = runCommand([PHP_BINARY, $contractTest], $repoRoot);
if ($contractExit !== 0) fail('Google ENGINE PHP regression contract failed.', $contractExit);

$scanRoot = $repoRoot . '/backend/engine/global_ecosystem/global_engine_ecosystem';
if (!is_dir($scanRoot)) fail('ENGINE source directory is missing: ' . $scanRoot);
$iterator = new RecursiveIteratorIterator(new RecursiveDirectoryIterator($scanRoot, FilesystemIterator::SKIP_DOTS));
$phpFiles = [];
foreach ($iterator as $file) {
    if ($file->isFile() && strtolower($file->getExtension()) === 'php') {
        $phpFiles[] = $file->getPathname();
    }
}
sort($phpFiles, SORT_STRING);
foreach ($phpFiles as $file) {
    $exitCode = runCommand([PHP_BINARY, '-l', $file], $repoRoot);
    if ($exitCode !== 0) fail('PHP syntax check failed: ' . $file, $exitCode);
}
echo 'PHP SYNTAX CHECK: ' . count($phpFiles) . " file(s) passed\n";
echo "GOOGLE ENGINE CI RESULT: PASS\n";
exit(0);
