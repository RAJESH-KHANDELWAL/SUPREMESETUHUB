<?php
declare(strict_types=1);

// Run the backend foundation global database PHP contract.
$test = dirname(__DIR__, 6) . '/backend/test/global_ecosystem/global_test_ecosystem/test_backend_foundation_global_database_ecosystem/test_backend_foundation_global_database_ecosystem.php';
if (!is_file($test)) {
    fwrite(STDERR, "Required test missing: {$test}\n");
    exit(2);
}
passthru(escapeshellarg(PHP_BINARY) . ' ' . escapeshellarg($test), $status);
exit($status);
