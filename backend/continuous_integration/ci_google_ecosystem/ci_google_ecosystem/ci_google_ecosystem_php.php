<?php
declare(strict_types=1);

/** Run the dedicated Google Ecosystem PHP regression contracts. */
function googleEcosystemFail(string $message, int $code = 2): never
{
    fwrite(STDERR, "GOOGLE ECOSYSTEM PHP CI ERROR: {$message}\n");
    exit($code);
}

function googleEcosystemRun(array $command, string $cwd): int
{
    $process = proc_open($command, [0 => STDIN, 1 => STDOUT, 2 => STDERR], $pipes, $cwd);
    if (!is_resource($process)) {
        googleEcosystemFail('Unable to start: ' . implode(' ', $command));
    }
    return proc_close($process);
}

$repoRoot = null;
for ($candidate = __DIR__; ; $candidate = dirname($candidate)) {
    if (is_dir($candidate . '/backend/test') && is_dir($candidate . '/continuous_integration')) {
        $repoRoot = $candidate;
        break;
    }
    $parent = dirname($candidate);
    if ($parent === $candidate) {
        break;
    }
}
if ($repoRoot === null) {
    googleEcosystemFail('Repository root could not be resolved.');
}

$testRoot = 'backend/test/global_ecosystem/global_test_ecosystem/php/global_ecosystem/global_php_ecosystem';
$tests = [
    'core' => [$testRoot . '/test_google_core_ecosystem.php'],
    'api' => [$testRoot . '/test_google_api_ecosystem.php'],
    'engine' => [$testRoot . '/test_google_engine_ecosystem.php'],
    'storage' => [$testRoot . '/test_google_storage_ecosystem.php'],
    'server' => [$testRoot . '/test_google_server_ecosystem.php'],
    'cloud' => [$testRoot . '/test_google_cloud_ecosystem.php'],
    'database' => [],
    'provider' => [],
];

$ecosystem = $argv[1] ?? 'all';
$allowed = array_merge(array_keys($tests), ['all']);
if (!in_array($ecosystem, $allowed, true)) {
    googleEcosystemFail(
        'Usage: php ci_google_ecosystem_php.php [core|api|engine|storage|server|cloud|database|provider|all]'
    );
}
$selected = $ecosystem === 'all' ? array_keys($tests) : [$ecosystem];
$files = [];
foreach ($selected as $name) {
    foreach ($tests[$name] as $relative) {
        $absolute = $repoRoot . '/' . $relative;
        if (!is_file($absolute)) {
            googleEcosystemFail("Required {$name} PHP test is missing: {$relative}");
        }
        $files[] = $absolute;
    }
}

if ($files === []) {
    echo 'GOOGLE ECOSYSTEM PHP CI: no PHP regression suite is defined for '
        . implode(', ', $selected) . ".\n";
    exit(0);
}

foreach ($files as $file) {
    echo 'PHP syntax: ' . substr($file, strlen($repoRoot) + 1) . "\n";
    $lint = googleEcosystemRun([PHP_BINARY, '-l', $file], $repoRoot);
    if ($lint !== 0) {
        googleEcosystemFail('PHP syntax check failed: ' . $file, $lint);
    }
}

foreach ($files as $file) {
    echo 'PHP test: ' . substr($file, strlen($repoRoot) + 1) . "\n";
    $result = googleEcosystemRun([PHP_BINARY, $file], $repoRoot);
    if ($result !== 0) {
        googleEcosystemFail('Regression test failed: ' . $file, $result);
    }
}

echo 'GOOGLE ECOSYSTEM PHP CI RESULT: PASS (' . count($files) . " test files)\n";
exit(0);
