<?php
declare(strict_types=1);

/** Repository Backend Android Ecosystem PHP CI entry point. */
$root = getcwd();
$suite = $root . '/test/global_ecosystem/global_test_ecosystem/test_backend_android_ecosystem/php';
$tests = glob($suite . '/*.php') ?: [];
if ($tests === []) {
    fwrite(STDERR, "Backend Android PHP tests missing: {$suite}\n");
    exit(2);
}
foreach ($tests as $test) {
    passthru(escapeshellarg(PHP_BINARY) . ' -l ' . escapeshellarg($test), $status);
    if ($status !== 0) exit($status);
    passthru(escapeshellarg(PHP_BINARY) . ' ' . escapeshellarg($test), $status);
    if ($status !== 0) exit($status);
}
