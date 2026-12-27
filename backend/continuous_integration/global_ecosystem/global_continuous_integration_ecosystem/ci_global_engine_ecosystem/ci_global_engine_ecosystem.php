<?php
declare(strict_types=1);

/** Backend-owned standalone GLOBAL ENGINE CI entry point. */
function fail(string $message, int $code = 2): void
{
    fwrite(STDERR, "GLOBAL ENGINE CI ERROR: {$message}\n");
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

$engineRelative = 'backend/engine/global_ecosystem/global_engine_ecosystem';
$repoRoot = null;
for ($candidate = __DIR__; ; $candidate = dirname($candidate)) {
    if (is_file($candidate . DIRECTORY_SEPARATOR . $engineRelative . DIRECTORY_SEPARATOR . 'manager.py')) {
        $repoRoot = $candidate;
        break;
    }
    $parent = dirname($candidate);
    if ($parent === $candidate) break;
}
if ($repoRoot === null) fail('Repository root not found (ENGINE root manager.py missing).');

$pythonRunner = __DIR__ . DIRECTORY_SEPARATOR . 'ci_global_engine_ecosystem.py';
if (!is_file($pythonRunner)) fail('Python CI runner is missing: ' . $pythonRunner);
$python = getenv('PYTHON') ?: (PHP_OS_FAMILY === 'Windows' ? 'python' : 'python3');

echo "BACKEND GLOBAL ENGINE CI: Python regression suite\n";
$pythonExit = runCommand([$python, $pythonRunner], $repoRoot);
if ($pythonExit !== 0) fail('Python regression suite failed.', $pythonExit);

$phpTestPaths = [
    'backend/test/global_ecosystem/global_test_ecosystem/test_global_engine_ecosystem/test_global_engine_ecosystem.php',
    'backend/test/global_ecosystem/global_test_ecosystem/test_global_provider_engine_ecosystem/test_global_provider_engine_ecosystem.php',
];
echo "BACKEND GLOBAL ENGINE CI: PHP structural regression tests\\n";
foreach ($phpTestPaths as $testPath) {
    $absoluteTestPath = $repoRoot . DIRECTORY_SEPARATOR . str_replace('/', DIRECTORY_SEPARATOR, $testPath);
    if (!is_file($absoluteTestPath)) fail('Required PHP test file is missing: ' . $testPath);
    $testExit = runCommand([PHP_BINARY, $absoluteTestPath], $repoRoot);
    if ($testExit !== 0) fail('PHP structural regression test failed: ' . $testPath, $testExit);
}

$scanRoot = $repoRoot . DIRECTORY_SEPARATOR . str_replace('/', DIRECTORY_SEPARATOR, $engineRelative);
$iterator = new RecursiveIteratorIterator(
    new RecursiveDirectoryIterator($scanRoot, FilesystemIterator::SKIP_DOTS)
);
$phpFiles = [];
foreach ($iterator as $fileInfo) {
    if ($fileInfo->isFile() && strtolower($fileInfo->getExtension()) === 'php') {
        $phpFiles[] = $fileInfo->getPathname();
    }
}
sort($phpFiles, SORT_STRING);
echo 'ENGINE PHP SYNTAX CHECK: ' . count($phpFiles) . " file(s)\n";
foreach ($phpFiles as $file) {
    $exitCode = runCommand([PHP_BINARY, '-l', $file], $repoRoot);
    if ($exitCode !== 0) fail('PHP syntax check failed: ' . $file, $exitCode);
}
echo "BACKEND GLOBAL ENGINE ECOSYSTEM CI RESULT: PASS (Python tests + compilation + PHP syntax)\n";
exit(0);
