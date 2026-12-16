<?php
declare(strict_types=1);
/** Folder-level CI entry point for Backend Global Foundation Ecosystem. */
$ciFolder = basename(dirname(__DIR__));
if (!str_starts_with($ciFolder, 'ci_')) { fwrite(STDERR, "Unexpected CI folder: {$ciFolder}\n"); exit(2); }
$domainName = substr($ciFolder, 3);
$root = __DIR__;
while (!is_file($root . '/backend/test/test_backend_global_foundation_ecosystem.php') && dirname($root) !== $root) $root = dirname($root);
$domain = $root . '/backend/foundation/global_ecosystem/global_foundation_ecosystem/' . $domainName;
$test = $root . '/backend/test/test_backend_global_foundation_ecosystem.php';
$manager = $root . '/backend/foundation/global_ecosystem/global_foundation_ecosystem/manager.php';
foreach ([$domain, $test, $manager] as $path) { if (!file_exists($path)) { fwrite(STDERR, "Missing CI target: {$path}\n"); exit(2); } }
foreach ([$manager, $test] as $file) { $status = 0; passthru(escapeshellarg(PHP_BINARY) . ' -l ' . escapeshellarg($file), $status); if ($status !== 0) exit($status); }
$status = 0; passthru(escapeshellarg(PHP_BINARY) . ' ' . escapeshellarg($test), $status);
if ($status !== 0) exit($status);
echo 'BACKEND GLOBAL FOUNDATION ECOSYSTEM / ' . strtoupper($domainName) . " CI: PASS\n";
