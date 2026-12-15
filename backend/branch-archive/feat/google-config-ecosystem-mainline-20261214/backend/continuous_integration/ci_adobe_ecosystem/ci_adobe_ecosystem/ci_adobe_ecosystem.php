<?php
declare(strict_types=1);

/** PHP validation entry point for the audited Adobe ecosystem suites. */
$root = dirname(__DIR__, 4);
$base = $root . '/backend';
$suites = [
    'core' => $base . '/core/global_ecosystem/global_core_ecosystem/adobe_core_ecosystem',
    'api' => $base . '/api/global_ecosystem/global_api_ecosystem/adobe_api_ecosystem',
    'storage' => $base . '/storage/global_ecosystem/global_storage_ecosystem/adobe_storage_ecosystem',
];
$suite = $argv[1] ?? 'all';
if (!in_array($suite, ['core', 'api', 'storage', 'all'], true)) {
    fwrite(STDERR, "Usage: php ci_adobe_ecosystem.php [core|api|storage|all]\n");
    exit(2);
}
$selected = $suite === 'all' ? array_keys($suites) : [$suite];
$files = [];
foreach ($selected as $name) {
    if (!is_dir($suites[$name])) {
        fwrite(STDERR, "ADOBE ECOSYSTEM CI: missing suite directory: {$suites[$name]}\n");
        exit(2);
    }
    $iterator = new RecursiveIteratorIterator(new RecursiveDirectoryIterator($suites[$name]));
    foreach ($iterator as $file) {
        if ($file->isFile() && strtolower($file->getExtension()) === 'php') {
            $files[] = $file->getPathname();
        }
    }
}
sort($files);
foreach ($files as $file) {
    passthru(escapeshellarg(PHP_BINARY) . ' -l ' . escapeshellarg($file), $status);
    if ($status !== 0) {
        exit($status);
    }
}
if (in_array('core', $selected, true)) {
    $coreTest = $suites['core'] . '/test_adobe_core_ecosystem.php';
    if (!is_file($coreTest)) {
        fwrite(STDERR, "ADOBE ECOSYSTEM CI: Adobe Core PHP contract test missing.\n");
        exit(2);
    }
    passthru(escapeshellarg(PHP_BINARY) . ' ' . escapeshellarg($coreTest), $status);
    if ($status !== 0) {
        exit($status);
    }
}
echo "ADOBE ECOSYSTEM PHP CI: PASS\n";
