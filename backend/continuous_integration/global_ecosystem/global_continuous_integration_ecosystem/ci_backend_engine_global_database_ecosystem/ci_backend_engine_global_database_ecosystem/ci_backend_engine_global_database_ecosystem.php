<?php
declare(strict_types=1);
/** BACKEND ENGINE GLOBAL DATABASE ECOSYSTEM PHP syntax and contract checks. */
$root = __DIR__;
while (!is_file($root . '/backend/__init__.py')) { $parent = dirname($root); if ($parent === $root) { fwrite(STDERR, "Repository root not found.\n"); exit(2); } $root = $parent; }
$sources = ["backend/engine/global_ecosystem/global_engine_ecosystem/database/global_ecosystem/global_database_ecosystem/manager.php"];
$tests = ["backend/test/global_ecosystem/global_test_ecosystem/test_backend_engine_global_database_ecosystem/test_backend_engine_global_database_ecosystem.php"];
$count = 0;
foreach (array_merge($sources, $tests) as $relative) {
    $file = $root . '/' . $relative;
    if (!is_file($file)) { fwrite(STDERR, "Required PHP target missing: {$relative}\n"); exit(2); }
    if (in_array($relative, $sources, true)) { passthru(escapeshellarg(PHP_BINARY) . ' -l ' . escapeshellarg($file), $status); }
    else { passthru(escapeshellarg(PHP_BINARY) . ' ' . escapeshellarg($file), $status); }
    if ($status !== 0) exit($status);
    $count++;
}
echo $count ? "BACKEND ENGINE GLOBAL DATABASE ECOSYSTEM PHP CI: PASS\n" : "BACKEND ENGINE GLOBAL DATABASE ECOSYSTEM PHP CI: NO PHP CONTRACT TARGET CONFIGURED; PYTHON CI IS AUTHORITATIVE\n";
