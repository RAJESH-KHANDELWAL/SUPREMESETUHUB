<?php
declare(strict_types=1);

$root = dirname(__DIR__, 7);
$files = 0;
foreach (['', 'backend/'] as $prefix) {
    foreach (['continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_adobe_ecosystem', 'test/global_ecosystem/global_test_ecosystem/test_adobe_ecosystem'] as $folder) {
        $iterator = new RecursiveIteratorIterator(new RecursiveDirectoryIterator(
            $root . '/' . $prefix . $folder, FilesystemIterator::SKIP_DOTS
        ));
        foreach ($iterator as $file) {
            if (!$file->isFile() || $file->getExtension() !== 'php') {
                continue;
            }
            $output = [];
            exec(escapeshellarg(PHP_BINARY) . ' -l ' . escapeshellarg($file->getPathname()), $output, $code);
            if ($code !== 0) {
                fwrite(STDERR, implode("\n", $output) . "\n");
                exit($code);
            }
            ++$files;
        }
    }
}
echo "Adobe test and CI syntax passed for $files PHP files.\n";
