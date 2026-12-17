<?php
declare(strict_types=1);

/**
 * Standalone Google API CI entry point.
 * Runs Python regression tests, PHP syntax checks and PHP/Python metadata parity.
 */

function fail(string $message, int $code = 2): void
{
    fwrite(STDERR, "GOOGLE API CI ERROR: {$message}\n");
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

$apiRelative = 'backend/api/global_ecosystem/global_api_ecosystem/google_api_ecosystem';
$repoRoot = null;
for ($candidate = __DIR__; ; $candidate = dirname($candidate)) {
    if (is_file($candidate . DIRECTORY_SEPARATOR . $apiRelative . DIRECTORY_SEPARATOR . 'README.md')) {
        $repoRoot = $candidate;
        break;
    }
    $parent = dirname($candidate);
    if ($parent === $candidate) {
        break;
    }
}
if ($repoRoot === null) {
    fail('Repository root not found (Google API README.md missing).');
}

$pythonRunner = __DIR__ . DIRECTORY_SEPARATOR . 'ci_google_api_ecosystem.py';
if (!is_file($pythonRunner)) {
    fail('Python CI runner is missing: ' . $pythonRunner);
}
$python = getenv('PYTHON') ?: (PHP_OS_FAMILY === 'Windows' ? 'python' : 'python3');

echo "GOOGLE API CI: Python regression suite\n";
$pythonExit = runCommand([$python, $pythonRunner], $repoRoot);
if ($pythonExit !== 0) {
    fail('Python regression suite failed.', $pythonExit);
}
echo "PYTHON GOOGLE API TESTS: PASS\n";

$apiRoot = $repoRoot . DIRECTORY_SEPARATOR . str_replace('/', DIRECTORY_SEPARATOR, $apiRelative);
$iterator = new RecursiveIteratorIterator(
    new RecursiveDirectoryIterator($apiRoot, FilesystemIterator::SKIP_DOTS)
);
$phpFiles = [];
foreach ($iterator as $fileInfo) {
    if ($fileInfo->isFile() && strtolower($fileInfo->getExtension()) === 'php') {
        $phpFiles[] = $fileInfo->getPathname();
    }
}
sort($phpFiles, SORT_STRING);

echo 'PHP SYNTAX CHECK: ' . count($phpFiles) . " file(s)\n";

$providerContract = $apiRoot . DIRECTORY_SEPARATOR . 'google_provider_api_ecosystem' . DIRECTORY_SEPARATOR . 'test_provider_api.php';
if (!is_file($providerContract)) {
    fail('Google Provider API PHP contract test is missing: ' . $providerContract);
}
$providerContractExit = runCommand([PHP_BINARY, $providerContract], $repoRoot);
if ($providerContractExit !== 0) {
    fail('Google Provider API PHP contract test failed.', $providerContractExit);
}
echo "GOOGLE PROVIDER API PHP CONTRACT: PASS\n";
foreach ($phpFiles as $file) {
    $exitCode = runCommand([PHP_BINARY, '-l', $file], $repoRoot);
    if ($exitCode !== 0) {
        fail('PHP syntax check failed: ' . $file, $exitCode);
    }
}

$managerPath = $apiRelative . '/manager.php';
$phpCode = '$manager = ' . var_export($managerPath, true) . ';'
    . 'require $manager;'
    . '$s = GoogleApiEcosystemManager::status();'
    . '$expected = ["success" => true, "provider" => "Google", "layer" => "API", '
    . '"api_count" => 129, "product_count" => 129, "api_family_count" => 23, '
    . '"adapter_family_count" => 23, "live_connection_verified" => false, '
    . '"api_calls_performed" => 0, "remote_requests_performed" => 0];'
    . 'foreach ($expected as $key => $value) { if (!array_key_exists($key, $s) || $s[$key] !== $value) { '
    . 'fwrite(STDERR, "PHP/PYTHON METADATA PARITY FAILED: {$key}\\n"); exit(1); } }'
    . 'echo "PHP/PYTHON METADATA PARITY: PASS\\n";';
$parityExit = runCommand([PHP_BINARY, '-r', $phpCode], $repoRoot);
if ($parityExit !== 0) {
    fail('PHP provider manager metadata parity failed.', $parityExit);
}

echo "GOOGLE API ECOSYSTEM CI RESULT: PASS (Python tests + PHP syntax + metadata parity)\n";
exit(0);
