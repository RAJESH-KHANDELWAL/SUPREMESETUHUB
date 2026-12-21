<?php
declare(strict_types=1);
/** PHP suite launcher for WORDPRESS ecosystem. */
$suite = getcwd() . '/backend/test/global_ecosystem/global_test_ecosystem/test_backend_global_wordpress_ecosystem/php';
$files = glob($suite . '/*.php') ?: [];
sort($files, SORT_STRING);
if (!$files) { fwrite(STDERR, "No tests found: {$suite}\n"); exit(1); }
$failures = 0;
foreach ($files as $file) {
    passthru(escapeshellarg(PHP_BINARY) . ' -l ' . escapeshellarg($file), $status);
    if ($status !== 0) $failures++;
    else { passthru(escapeshellarg(PHP_BINARY) . ' ' . escapeshellarg($file), $run); if ($run !== 0) $failures++; }
}
exit($failures === 0 ? 0 : 1);
