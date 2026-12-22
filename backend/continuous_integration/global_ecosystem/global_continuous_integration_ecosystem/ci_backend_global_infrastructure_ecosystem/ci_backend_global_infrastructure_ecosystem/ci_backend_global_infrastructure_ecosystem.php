<?php
declare(strict_types=1);
/** PHP syntax validation for Global Infrastructure Ecosystem. */
$root = __DIR__;
while ($root !== dirname($root) && !is_dir($root . "/backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem")) { $root = dirname($root); }
if (!is_dir($root . "/backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem")) { fwrite(STDERR, "Repository root not found\n"); exit(2); }
foreach (["backend/infrastructure/global_ecosystem", "backend/infrastructure/backup", "backend/infrastructure/rebackup", "backend/infrastructure/recovery", "backend/infrastructure/rerecovery", "backend/infrastructure/database", "backend/infrastructure/redatabase", "backend/infrastructure/history", "backend/infrastructure/rehistory", "backend/infrastructure/storage", "backend/infrastructure/restorage", "backend/infrastructure/sync", "backend/infrastructure/resync"] as $relative) {
    $directory = $root . "/" . $relative;
    if (!is_dir($directory)) { fwrite(STDERR, "Required directory missing: {$relative}\n"); exit(2); }
    $iterator = new RecursiveIteratorIterator(new RecursiveDirectoryIterator($directory, FilesystemIterator::SKIP_DOTS));
    foreach ($iterator as $entry) {
        if (!$entry->isFile() || strtolower($entry->getExtension()) !== "php") continue;
        passthru(escapeshellarg(PHP_BINARY) . " -l " . escapeshellarg($entry->getPathname()), $status);
        if ($status !== 0) exit($status);
    }
}
echo "BACKEND GLOBAL INFRASTRUCTURE ECOSYSTEM PHP CI: PASS\n";
