<?php
declare(strict_types=1);

/** Repository-level Adobe ecosystem test entry point; delegates to Backend. */
$root = dirname(__DIR__, 5);
$runner = $root . '/backend/test/global_ecosystem/global_test_ecosystem/test_adobe_ecosystem/php/php_adobe_ecosystem.php';
if (!is_file($runner)) {
    fwrite(STDERR, "Missing Backend Adobe PHP test runner.\n");
    exit(2);
}
passthru(escapeshellarg(PHP_BINARY) . ' ' . escapeshellarg($runner), $status);
exit($status);
