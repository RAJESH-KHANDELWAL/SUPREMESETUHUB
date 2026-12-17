<?php
declare(strict_types=1);

/** Combined Google STORAGE CI entry point: Python tests, PHP contracts and syntax lint. */

function fail(string $message, int $code = 2): void
{
    fwrite(STDERR, "GOOGLE STORAGE CI ERROR: {$message}\n");
    exit($code);
}

function runCommand(array $command, string $cwd): int
{
    $process = proc_open($command, [0 => STDIN, 1 => STDOUT, 2 => STDERR], $pipes, $cwd);
    if (!is_resource($process)) fail('Could not start command: ' . implode(' ', $command));
    return proc_close($process);
}

$storageRelative = '/backend/storage/global_ecosystem/global_storage_ecosystem/google_storage_ecosystem/manager.py';
$repoRoot = null;
for ($candidate = __DIR__; ; $candidate = dirname($candidate)) {
    if (is_file($candidate . $storageRelative)) { $repoRoot = $candidate; break; }
    $parent = dirname($candidate);
    if ($parent === $candidate) break;
}
if ($repoRoot === null) fail('Repository root or Google STORAGE package is missing.');

$runner = __DIR__ . '/ci_google_storage_extended_regression.py';
if (!is_file($runner)) fail('Python CI runner is missing: ' . $runner);
$python = getenv('PYTHON') ?: (PHP_OS_FAMILY === 'Windows' ? 'python' : 'python3');

echo "GOOGLE STORAGE CI: Python regression and catalog checks\n";
$pythonExit = runCommand([$python, $runner], $repoRoot);
if ($pythonExit !== 0) fail('Python regression and catalog checks failed.', $pythonExit);

$scanRoot = dirname($repoRoot . $storageRelative);
$phpTest = $scanRoot . '/tests/test_manager.php';
if (!is_file($phpTest)) fail('Required PHP contract test is missing: ' . $phpTest);
echo "GOOGLE STORAGE CI: PHP manager contract tests\n";
$phpTestExit = runCommand([PHP_BINARY, $phpTest], $repoRoot);
if ($phpTestExit !== 0) fail('PHP manager contract tests failed.', $phpTestExit);

$iterator = new RecursiveIteratorIterator(new RecursiveDirectoryIterator($scanRoot, FilesystemIterator::SKIP_DOTS));
$phpFiles = [];
foreach ($iterator as $file) {
    if ($file->isFile() && strtolower($file->getExtension()) === 'php') $phpFiles[] = $file->getPathname();
}
sort($phpFiles, SORT_STRING);
if ($phpFiles === []) fail('No Google STORAGE PHP files found.');
foreach ($phpFiles as $file) {
    $exitCode = runCommand([PHP_BINARY, '-l', $file], $repoRoot);
    if ($exitCode !== 0) fail('PHP syntax check failed: ' . $file, $exitCode);
}
echo 'PHP SYNTAX CHECK: ' . count($phpFiles) . " file(s) passed\n";
$providerStorageTest = $scanRoot . '/google_provider_storage_ecosystem/test_provider_storage.php';
if (!is_file($providerStorageTest)) fail('Google Provider STORAGE PHP contract test is missing: ' . $providerStorageTest);
echo "GOOGLE PROVIDER STORAGE CI: official-source PHP contract\n";
$providerExit = runCommand([PHP_BINARY, $providerStorageTest], $repoRoot);
if ($providerExit !== 0) fail('Google Provider STORAGE PHP contract test failed.', $providerExit);
echo "GOOGLE STORAGE CI RESULT: PASS (Python + PHP syntax + Storage contracts)\n";
exit(0);
