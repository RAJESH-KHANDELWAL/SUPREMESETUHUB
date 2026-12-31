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
$canonicalCi = $repoRoot . '/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_storage_ecosystem';
$backendCi = $repoRoot . '/backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_storage_ecosystem';
$rootReadme = $canonicalCi . '/README.md';
$backendReadme = $backendCi . '/README.md';
$rootPython = $canonicalCi . '/ci_google_storage_ecosystem.py';
$rootPhp = $canonicalCi . '/ci_google_storage_ecosystem.php';
if (!is_file($rootReadme) || !is_file($backendReadme)) fail('Google Storage CI README mirror is missing.');
if (!hash_equals(hash_file('sha256', $rootReadme), hash_file('sha256', $backendReadme))) fail('Google Storage CI README mirror differs.');
if (!is_file($rootPython) || strpos((string) file_get_contents($rootPython), 'runpy.run_path(str(runner)') === false) fail('Root Python compatibility wrapper does not delegate to backend runner.');
if (!is_file($rootPhp) || strpos((string) file_get_contents($rootPhp), '/backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_storage_ecosystem/') === false) fail('Root PHP compatibility wrapper does not delegate to backend runner.');
$python = getenv('PYTHON') ?: (PHP_OS_FAMILY === 'Windows' ? 'python' : 'python3');
echo "GOOGLE STORAGE CI: canonical Python regression suite (executed once)\n";
$pythonExit = runCommand([$python, $backendCi . '/ci_google_storage_ecosystem.py'], $repoRoot);
if ($pythonExit !== 0) fail('Python regression suite failed.', $pythonExit);
$packageRoot = $repoRoot . DIRECTORY_SEPARATOR . str_replace('/', DIRECTORY_SEPARATOR, $packageRelative);
$iterator = new RecursiveIteratorIterator(new RecursiveDirectoryIterator($packageRoot, FilesystemIterator::SKIP_DOTS));
$phpFiles = [];
foreach ($iterator as $file) if ($file->isFile() && strtolower($file->getExtension()) === 'php') $phpFiles[] = $file->getPathname();
sort($phpFiles, SORT_STRING);
foreach ($phpFiles as $file) { $exitCode = runCommand([PHP_BINARY, '-l', $file], $repoRoot); if ($exitCode !== 0) fail('PHP syntax check failed: ' . $file, $exitCode); }
echo 'PHP SYNTAX CHECK: ' . count($phpFiles) . " file(s) passed\n";
$managerContract = $packageRoot . '/tests/test_manager.php';
if (!is_file($managerContract)) fail('Google Storage PHP manager contract test is missing.');
$managerExit = runCommand([PHP_BINARY, $managerContract], $repoRoot);
if ($managerExit !== 0) fail('Google Storage PHP manager contract test failed.', $managerExit);
$phpRegression = $repoRoot . '/backend/test/global_ecosystem/global_test_ecosystem/test_google_ecosystem/php/php_google_storage_ecosystem/test_google_storage_ecosystem.php';
if (!is_file($phpRegression)) fail('Google Storage PHP regression test is missing.');
$testExit = runCommand([PHP_BINARY, $phpRegression], $repoRoot);
if ($testExit !== 0) fail('Google Storage PHP regression test failed.', $testExit);
echo "GOOGLE STORAGE CI RESULT: PASS (Python tests + PHP syntax + PHP contract)\n";
exit(0);
