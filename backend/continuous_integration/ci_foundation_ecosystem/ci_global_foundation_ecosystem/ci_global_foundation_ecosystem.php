<?php
declare(strict_types=1);
/** Focused Global Foundation Ecosystem PHP checks for SUPREMESETUHUB. */
$root = dirname(__DIR__, 4);
$tests = ["backend/test/test_backend_global_foundation_ecosystem.php"];
$lintDirectories = [];
foreach ($tests as $relative) {
    $file = $root . '/' . $relative;
    if (!is_file($file)) {
        fwrite(STDERR, "GLOBAL FOUNDATION ECOSYSTEM PHP CI test missing: {$relative}\n");
        exit(2);
    }
    $status = 0;
    passthru(escapeshellarg(PHP_BINARY) . ' ' . escapeshellarg($file), $status);
    if ($status !== 0) exit($status);
}
foreach ($lintDirectories as $relative) {
    $directory = $root . '/' . $relative;
    if (!is_dir($directory)) {
        fwrite(STDERR, "GLOBAL FOUNDATION ECOSYSTEM PHP CI directory missing: {$relative}\n");
        exit(2);
    }
    $iterator = new RecursiveIteratorIterator(new RecursiveDirectoryIterator($directory, FilesystemIterator::SKIP_DOTS));
    foreach ($iterator as $entry) {
        if (!$entry->isFile() || strtolower($entry->getExtension()) !== 'php') continue;
        $status = 0;
        passthru(escapeshellarg(PHP_BINARY) . ' -l ' . escapeshellarg($entry->getPathname()), $status);
        if ($status !== 0) exit($status);
    }
}
echo "GLOBAL FOUNDATION ECOSYSTEM PHP CI: PASS\n";
