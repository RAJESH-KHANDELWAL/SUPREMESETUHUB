<?php
declare(strict_types=1);

$root = dirname(__DIR__, 5);
$selected = $argv[1] ?? 'all';
if (in_array($selected, ['all', 'api', 'provider', 'provider_api'], true)) {
    $files = new RecursiveIteratorIterator(new RecursiveDirectoryIterator(
        $root . '/backend/api/global_ecosystem/global_api_ecosystem/adobe_api_ecosystem',
        FilesystemIterator::SKIP_DOTS
    ));
    $count = 0;
    foreach ($files as $file) {
        if ($file->isFile() && $file->getExtension() === 'php') {
            $output = [];
            exec(escapeshellarg(PHP_BINARY) . ' -l ' . escapeshellarg($file->getPathname()), $output, $code);
            if ($code !== 0) {
                fwrite(STDERR, implode("\n", $output) . "\n");
                exit($code);
            }
            ++$count;
        }
    }
    if (!$count) {
        throw new RuntimeException('Missing Adobe API PHP files.');
    }
    echo "Adobe API PHP lint passed for $count files.\n";
}
require $root . '/backend/test/global_ecosystem/global_test_ecosystem/test_adobe_ecosystem/test_adobe_ecosystem.php';
