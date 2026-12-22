<?php
declare(strict_types=1);

/** Central Google Ecosystem CI entry point: Python tests followed by PHP lint. */
function fail(string $message, int $code = 2): void {
    fwrite(STDERR, "GOOGLE ECOSYSTEM CI ERROR: {$message}\n");
    exit($code);
}
function runCommand(array $command, string $cwd): int {
    $process = proc_open($command, [0 => STDIN, 1 => STDOUT, 2 => STDERR], $pipes, $cwd);
    if (!is_resource($process)) {
        fail('Could not start command: ' . implode(' ', $command));
    }
    return proc_close($process);
}
$repoRoot = null;
for ($candidate = __DIR__; ; $candidate = dirname($candidate)) {
    if (is_file($candidate . '/backend/global_ecosystem/google_ecosystem/manager.php')) {
        $repoRoot = $candidate;
        break;
    }
    $parent = dirname($candidate);
    if ($parent === $candidate) break;
}
if ($repoRoot === null) fail('Repository root not found.');
$pythonRunner = __DIR__ . '/ci_google_ecosystem.py';
if (!is_file($pythonRunner)) fail('Python CI runner is missing.');
$python = getenv('PYTHON') ?: (PHP_OS_FAMILY === 'Windows' ? 'python' : 'python3');
echo "GOOGLE ECOSYSTEM CI: Python provider tests\n";
$code = runCommand([$python, $pythonRunner], $repoRoot);
if ($code !== 0) fail('Python provider tests failed.', $code);
$providerRoot = $repoRoot . '/backend/global_ecosystem/google_ecosystem';
$iterator = new RecursiveIteratorIterator(new RecursiveDirectoryIterator($providerRoot, FilesystemIterator::SKIP_DOTS));
$count = 0;
foreach ($iterator as $file) {
    if ($file->isFile() && strtolower($file->getExtension()) === 'php') {
        $code = runCommand([PHP_BINARY, '-l', $file->getPathname()], $repoRoot);
        if ($code !== 0) fail('PHP syntax check failed: ' . $file->getPathname(), $code);
        $count++;
    }
}
echo "GOOGLE ECOSYSTEM PHP SYNTAX: PASS ({$count} files)\n";
echo "GOOGLE ECOSYSTEM CI RESULT: PASS\n";
