<?php
declare(strict_types=1);

$root = null;
$candidate = __DIR__;
while (true) {
    if (is_dir($candidate . '/backend/api/global_ecosystem/global_api_ecosystem/adobe_api_ecosystem')) {
        $root = $candidate;
        break;
    }
    $parent = dirname($candidate);
    if ($parent === $candidate) {
        break;
    }
    $candidate = $parent;
}

if ($root === null) {
    fwrite(STDERR, "Unable to locate SUPREMESETUHUB repository root.\n");
    exit(2);
}

$test = $root . '/backend/test/global_ecosystem/global_test_ecosystem/test_adobe_ecosystem/php/php_adobe_provider_api_ecosystem/test_adobe_provider_api_ecosystem.php';
if (!is_file($test)) {
    fwrite(STDERR, "Missing Adobe provider API PHP test: {$test}\n");
    exit(2);
}

passthru(escapeshellarg(PHP_BINARY) . ' ' . escapeshellarg($test), $status);
exit($status);
