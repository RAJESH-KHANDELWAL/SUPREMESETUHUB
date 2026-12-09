<?php
declare(strict_types=1);

/** Combined Google Storage CI: Python tests, PHP syntax, PHP manager contract. */
function fail(string $message, int $code = 2): void
{
    fwrite(STDERR, "GOOGLE STORAGE CI ERROR: {$message}\n");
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

$packageRelative = 'backend/storage/global_ecosystem/global_storage_ecosystem/google_storage_ecosystem';
$repoRoot = null;
for ($candidate = __DIR__; ; $candidate = dirname($candidate)) {
    if (is_file($candidate . DIRECTORY_SEPARATOR . $packageRelative . DIRECTORY_SEPARATOR . 'manager.php')) {
        $repoRoot = $candidate;
        break;
    }
    $parent = dirname($candidate);
    if ($parent === $candidate) break;
}
if ($repoRoot === null) fail('Repository root or Google Storage manager is missing.');

$pythonRunner = __DIR__ . DIRECTORY_SEPARATOR . 'ci_google_storage_ecosystem.py';
if (!is_file($pythonRunner)) fail('Python CI runner is missing: ' . $pythonRunner);
$python = getenv('PYTHON') ?: (PHP_OS_FAMILY === 'Windows' ? 'python' : 'python3');

echo "GOOGLE STORAGE CI: Python regression suite\n";
$pythonExit = runCommand([$python, $pythonRunner], $repoRoot);
if ($pythonExit !== 0) fail('Python regression suite failed.', $pythonExit);

$packageRoot = $repoRoot . DIRECTORY_SEPARATOR . str_replace('/', DIRECTORY_SEPARATOR, $packageRelative);
$iterator = new RecursiveIteratorIterator(new RecursiveDirectoryIterator($packageRoot, FilesystemIterator::SKIP_DOTS));
$phpFiles = [];
foreach ($iterator as $file) {
    if ($file->isFile() && strtolower($file->getExtension()) === 'php') $phpFiles[] = $file->getPathname();
}
sort($phpFiles, SORT_STRING);
foreach ($phpFiles as $file) {
    $exitCode = runCommand([PHP_BINARY, '-l', $file], $repoRoot);
    if ($exitCode !== 0) fail('PHP syntax check failed: ' . $file, $exitCode);
}
echo 'PHP SYNTAX CHECK: ' . count($phpFiles) . " file(s) passed\n";

$phpRegression = $repoRoot . '/backend/test/global_ecosystem/global_test_ecosystem/php/global_ecosystem/global_php_ecosystem/test_google_storage_ecosystem.php';
if (!is_file($phpRegression)) fail('Google Storage PHP regression test is missing.');
$testExit = runCommand([PHP_BINARY, $phpRegression], $repoRoot);
if ($testExit !== 0) fail('Google Storage PHP regression test failed.', $testExit);

echo "GOOGLE STORAGE CI RESULT: PASS (Python tests + PHP syntax + PHP contract)\n";
exit(0);
