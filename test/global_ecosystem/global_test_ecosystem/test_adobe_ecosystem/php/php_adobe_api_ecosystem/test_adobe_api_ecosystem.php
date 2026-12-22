<?php
declare(strict_types=1);

/** Repository-level Adobe API test mirror; executes the canonical Backend suite. */
$root = dirname(__DIR__, 6);
$test = $root . '/backend/test/global_ecosystem/global_test_ecosystem/test_adobe_ecosystem/php/php_adobe_api_ecosystem/test_adobe_api_ecosystem.php';
if (!is_file($test)) {
    fwrite(STDERR, "Missing Backend Adobe API PHP test.\n");
    exit(2);
}
require $test;
