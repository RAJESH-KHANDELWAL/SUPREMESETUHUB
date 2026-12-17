<?php
declare(strict_types=1);

/** Offline structural parity checks for all 13 Google CI categories. */
$repositoryRoot = dirname(__DIR__, 4);
$rootCi = $repositoryRoot . '/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem';
$backendCi = $repositoryRoot . '/backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem';
$categories = [
    'api',
    'cloud',
    'config',
    'core',
    'database',
    'dns',
    'engine',
    'integration',
    'model',
    'monitoring',
    'provider',
    'server',
    'storage',
];

function requireFile(bool $condition, string $message): void
{
    if (!$condition) {
        throw new RuntimeException($message);
    }
}

foreach ($categories as $category) {
    $folder = 'ci_google_' . $category . '_ecosystem';
    foreach ([$rootCi, $backendCi] as $ciRoot) {
        $directory = $ciRoot . '/' . $folder;
        requireFile(is_dir($directory), 'Missing Google CI category: ' . $directory);
        requireFile(is_file($directory . '/' . $folder . '.py'), 'Missing Python CI entry point: ' . $directory);
        requireFile(is_file($directory . '/' . $folder . '.php'), 'Missing PHP CI entry point: ' . $directory);
    }
}

$expected = array_map(static fn(string $category): string => 'ci_google_' . $category . '_ecosystem', $categories);
sort($expected);
foreach ([$rootCi, $backendCi] as $ciRoot) {
    $actual = [];
    foreach (glob($ciRoot . '/ci_google_*_ecosystem', GLOB_ONLYDIR) ?: [] as $directory) {
        $name = basename($directory);
        if ($name !== 'ci_google_ecosystem') {
            $actual[] = $name;
        }
    }
    sort($actual);
    requireFile($actual === $expected, 'Google CI category inventory must contain exactly 13 expected categories: ' . $ciRoot);
}

echo "GOOGLE ECOSYSTEM CATEGORY PARITY: 13/13 PASS\n";
