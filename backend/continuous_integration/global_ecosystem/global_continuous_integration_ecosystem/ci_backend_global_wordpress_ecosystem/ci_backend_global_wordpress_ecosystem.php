<?php
declare(strict_types=1);

/** WORDPRESS ecosystem PHP CI entry point. */
$root = getcwd();
$suite = $root . DIRECTORY_SEPARATOR . str_replace('/', DIRECTORY_SEPARATOR, 'backend/test/global_ecosystem/global_test_ecosystem/test_backend_global_wordpress_ecosystem');
if (!is_dir($suite)) {
    fwrite(STDERR, "PHP test suite missing: {$suite}\n");
    exit(1);
}
$tests = glob($suite . DIRECTORY_SEPARATOR . 'test_*.php') ?: [];
sort($tests, SORT_STRING);
if ($tests === []) {
    fwrite(STDERR, "No PHP tests found in {$suite}\n");
    exit(1);
}
$failures = 0;
foreach ($tests as $file) {
    passthru(escapeshellarg(PHP_BINARY) . ' -l ' . escapeshellarg($file), $lint);
    if ($lint !== 0) { $failures++; continue; }
    passthru(escapeshellarg(PHP_BINARY) . ' ' . escapeshellarg($file), $status);
    if ($status !== 0) $failures++;
}
exit($failures === 0 ? 0 : 1);
