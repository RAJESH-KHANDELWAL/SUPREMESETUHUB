<?php
declare(strict_types=1);
$root = dirname(__DIR__, 6);
$test = $root . '/backend/test/global_ecosystem/global_test_ecosystem/test_adobe_ecosystem/php/php_adobe_storage_ecosystem/test_adobe_storage_ecosystem.php';
if (!is_file($test)) { fwrite(STDERR, "Missing Adobe STORAGE PHP test.\n"); exit(2); }
passthru(escapeshellarg(PHP_BINARY) . ' ' . escapeshellarg($test), $status);
exit($status);
