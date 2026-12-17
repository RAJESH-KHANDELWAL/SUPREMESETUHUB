<?php
declare(strict_types=1);
/** PHP syntax validation for Backend Infrastructure. */
$root = __DIR__;
while ($root !== dirname($root) && !is_dir($root . "/backend/infrastructure")) { $root = dirname($root); }
if (!is_dir($root . "/backend/infrastructure")) { fwrite(STDERR, "Repository root not found\n"); exit(2); }
foreach (["backend/infrastructure", "frontend/infrastructure"] as $relative) {
    $directory = $root . "/" . $relative;
    if (!is_dir($directory)) { fwrite(STDERR, "Required directory missing: {$relative}\n"); exit(2); }
    $iterator = new RecursiveIteratorIterator(new RecursiveDirectoryIterator($directory, FilesystemIterator::SKIP_DOTS));
    foreach ($iterator as $entry) {
        if (!$entry->isFile() || strtolower($entry->getExtension()) !== "php") continue;
        passthru(escapeshellarg(PHP_BINARY) . " -l " . escapeshellarg($entry->getPathname()), $status);
        if ($status !== 0) exit($status);
    }
}
echo "BACKEND INFRASTRUCTURE PHP CI: PASS\n";
