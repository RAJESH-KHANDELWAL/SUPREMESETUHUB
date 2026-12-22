<?php
declare(strict_types=1);

/** Google STORAGE CI: offline Python tests, PHP contract tests and syntax validation. */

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

$storageRelative = '/backend/storage/global_ecosystem/global_storage_ecosystem/google_storage_ecosystem/service.py';
$repoRoot = null;
for ($candidate = __DIR__; ; $candidate = dirname($candidate)) {
    if (is_file($candidate . $storageRelative)) {
        $repoRoot = $candidate;
        break;
    }
    $parent = dirname($candidate);
    if ($parent === $candidate) break;
}
if ($repoRoot === null) fail('Repository root or Google STORAGE package is missing.');

$runner = __DIR__ . '/ci_google_storage_ecosystem.py';
if (!is_file($runner)) fail('Python CI runner is missing: ' . $runner);

$mirrorPairs = [
    [$repoRoot . '/ci_google_storage_ecosystem/ci_google_storage_ecosystem.py', $repoRoot . '/backend/ci_google_storage_ecosystem/ci_google_storage_ecosystem.py'],
    [$repoRoot . '/ci_google_storage_ecosystem/ci_google_storage_ecosystem.php', $repoRoot . '/backend/ci_google_storage_ecosystem/ci_google_storage_ecosystem.php'],
    [$repoRoot . '/ci_google_storage_ecosystem/README.md', $repoRoot . '/backend/ci_google_storage_ecosystem/README.md'],
];
foreach ($mirrorPairs as [$primary, $mirror]) {
    if (!is_file($primary) || !is_file($mirror)) {
        fail('Mirrored CI file is missing: ' . $primary . ' / ' . $mirror);
    }
    if (file_get_contents($primary) !== file_get_contents($mirror)) {
        fail('Mirrored CI files differ: ' . $primary . ' / ' . $mirror);
    }
}

$python = getenv('PYTHON') ?: (PHP_OS_FAMILY === 'Windows' ? 'python' : 'python3');

echo "GOOGLE STORAGE CI: Python regression suite\n";
$pythonExit = runCommand([$python, $runner], $repoRoot);
if ($pythonExit !== 0) fail('Python regression suite failed.', $pythonExit);

$scanRoot = $repoRoot . '/backend/storage/global_ecosystem/global_storage_ecosystem/google_storage_ecosystem';
$iterator = new RecursiveIteratorIterator(new RecursiveDirectoryIterator($scanRoot, FilesystemIterator::SKIP_DOTS));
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

$phpTest = $scanRoot . '/tests/test_manager.php';
if (!is_file($phpTest)) fail('Required PHP contract test is missing: ' . $phpTest);
echo "GOOGLE STORAGE CI: PHP contract tests\n";
$phpTestExit = runCommand([PHP_BINARY, $phpTest], $repoRoot);
if ($phpTestExit !== 0) fail('PHP contract tests failed.', $phpTestExit);

echo "GOOGLE STORAGE CI RESULT: PASS (Python tests + PHP syntax + PHP contract tests)\n";
exit(0);
