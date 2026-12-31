<?php
declare(strict_types=1);
/** Combined Google CLOUD CI: offline Python tests and PHP syntax validation. */
function fail(string $message, int $code = 2): void { fwrite(STDERR, "GOOGLE CLOUD CI ERROR: {$message}\n"); exit($code); }
function runCommand(array $command, string $cwd): int {
    $process = proc_open($command, [0 => STDIN, 1 => STDOUT, 2 => STDERR], $pipes, $cwd);
    if (!is_resource($process)) fail('Could not start command: ' . implode(' ', $command));
    return proc_close($process);
}
$package = 'backend/cloud/global_ecosystem/global_cloud_ecosystem/google_cloud_ecosystem';
$repoRoot = null;
for ($candidate = __DIR__; ; $candidate = dirname($candidate)) {
    if (is_file($candidate . DIRECTORY_SEPARATOR . $package . DIRECTORY_SEPARATOR . 'manager.py')) { $repoRoot = $candidate; break; }
    $parent = dirname($candidate); if ($parent === $candidate) break;
}
if ($repoRoot === null) fail('Repository root or Google CLOUD package is missing.');
$runner = __DIR__ . DIRECTORY_SEPARATOR . 'ci_google_cloud_ecosystem.py';
if (!is_file($runner)) fail('Python CI runner is missing.');
$python = getenv('PYTHON') ?: (PHP_OS_FAMILY === 'Windows' ? 'python' : 'python3');
echo "GOOGLE CLOUD CI: Python catalogue regression suite\n";
$code = runCommand([$python, $runner], $repoRoot);
if ($code !== 0) fail('Python regression suite failed.', $code);
$scanRoots = [
    $repoRoot . DIRECTORY_SEPARATOR . $package,
    $repoRoot . DIRECTORY_SEPARATOR . 'backend/global_ecosystem/google_ecosystem/google_cloud_ecosystem',
];
$count = 0;
foreach ($scanRoots as $scanRoot) {
    $iterator = new RecursiveIteratorIterator(new RecursiveDirectoryIterator($scanRoot, FilesystemIterator::SKIP_DOTS));
    foreach ($iterator as $file) {
        if ($file->isFile() && strtolower($file->getExtension()) === 'php') {
            $code = runCommand([PHP_BINARY, '-l', $file->getPathname()], $repoRoot);
            if ($code !== 0) fail('PHP syntax check failed: ' . $file->getPathname(), $code);
            $count++;
        }
    }
}
echo "PHP SYNTAX CHECK: {$count} file(s) passed\n";
$phpRegression = $repoRoot . '/backend/test/global_ecosystem/global_test_ecosystem/test_google_ecosystem/php/php_google_cloud_ecosystem/test_google_cloud_ecosystem.php';
if (!is_file($phpRegression)) fail('Google CLOUD PHP regression test is missing.');
$testExit = runCommand([PHP_BINARY, $phpRegression], $repoRoot);
if ($testExit !== 0) fail('Google CLOUD PHP regression test failed.', $testExit);
echo "GOOGLE CLOUD CI RESULT: PASS\n";
exit(0);
