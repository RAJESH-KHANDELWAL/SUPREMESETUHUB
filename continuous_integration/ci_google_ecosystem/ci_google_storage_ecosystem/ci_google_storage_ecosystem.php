<?php
declare(strict_types=1);
function fail(string $message, int $code = 2): void { fwrite(STDERR, "GOOGLE STORAGE CI ERROR: {$message}\n"); exit($code); }
function runCommand(array $command, string $cwd): int {
    $process = proc_open($command, [0 => STDIN, 1 => STDOUT, 2 => STDERR], $pipes, $cwd);
    if (!is_resource($process)) fail('Could not start command: ' . implode(' ', $command));
    return proc_close($process);
}
$packageRelative = 'backend/storage/global_ecosystem/global_storage_ecosystem/google_storage_ecosystem';
$repoRoot = null;
for ($candidate = __DIR__; ; $candidate = dirname($candidate)) {
    if (is_file($candidate . DIRECTORY_SEPARATOR . $packageRelative . DIRECTORY_SEPARATOR . 'manager.php')) { $repoRoot = $candidate; break; }
    $parent = dirname($candidate); if ($parent === $candidate) break;
}
if ($repoRoot === null) fail('Repository root or Google Storage manager is missing.');
$canonicalCi = $repoRoot . '/continuous_integration/ci_google_ecosystem/ci_google_storage_ecosystem';
$backendCi = $repoRoot . '/backend/continuous_integration/ci_google_ecosystem/ci_google_storage_ecosystem';
foreach (['ci_google_storage_ecosystem.py', 'ci_google_storage_ecosystem.php', 'README.md'] as $name) {
    $primary = $canonicalCi . '/' . $name;
    $mirror = $backendCi . '/' . $name;
    if (!is_file($primary) || !is_file($mirror)) fail("CI mirror is missing: {$primary} / {$mirror}");
    if (!hash_equals(hash_file('sha256', $primary), hash_file('sha256', $mirror))) fail("CI mirror differs: {$primary} / {$mirror}");
}
$python = getenv('PYTHON') ?: (PHP_OS_FAMILY === 'Windows' ? 'python' : 'python3');
echo "GOOGLE STORAGE CI: canonical Python regression suite (executed once)\n";
$pythonExit = runCommand([$python, $canonicalCi . '/ci_google_storage_ecosystem.py'], $repoRoot);
if ($pythonExit !== 0) fail('Python regression suite failed.', $pythonExit);
$packageRoot = $repoRoot . DIRECTORY_SEPARATOR . str_replace('/', DIRECTORY_SEPARATOR, $packageRelative);
$iterator = new RecursiveIteratorIterator(new RecursiveDirectoryIterator($packageRoot, FilesystemIterator::SKIP_DOTS));
$phpFiles = [];
foreach ($iterator as $file) if ($file->isFile() && strtolower($file->getExtension()) === 'php') $phpFiles[] = $file->getPathname();
sort($phpFiles, SORT_STRING);
foreach ($phpFiles as $file) { $exitCode = runCommand([PHP_BINARY, '-l', $file], $repoRoot); if ($exitCode !== 0) fail('PHP syntax check failed: ' . $file, $exitCode); }
echo 'PHP SYNTAX CHECK: ' . count($phpFiles) . " file(s) passed\n";
$phpRegression = $repoRoot . '/backend/test/global_ecosystem/global_test_ecosystem/php/global_ecosystem/global_php_ecosystem/test_google_storage_ecosystem.php';
if (!is_file($phpRegression)) fail('Google Storage PHP regression test is missing.');
$testExit = runCommand([PHP_BINARY, $phpRegression], $repoRoot);
if ($testExit !== 0) fail('Google Storage PHP regression test failed.', $testExit);

$providerStorageTest = $packageRoot . '/google_provider_storage_ecosystem/test_provider_storage.php';
if (!is_file($providerStorageTest)) fail('Google Provider STORAGE PHP contract test is missing.');
echo "GOOGLE PROVIDER STORAGE CI: official-data PHP contract\n";
$providerStorageExit = runCommand([PHP_BINARY, $providerStorageTest], $repoRoot);
if ($providerStorageExit !== 0) fail('Google Provider STORAGE PHP contract failed.', $providerStorageExit);
echo "GOOGLE STORAGE CI RESULT: PASS (Python tests + PHP syntax + PHP contract)\n";
exit(0);
