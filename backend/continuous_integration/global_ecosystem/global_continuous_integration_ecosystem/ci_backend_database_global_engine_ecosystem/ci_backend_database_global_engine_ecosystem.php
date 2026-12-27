<?php
declare(strict_types=1);
/** BACKEND DATABASE GLOBAL ENGINE ECOSYSTEM CI entry point. */
$runner = __DIR__ . '/ci_backend_database_global_engine_ecosystem/ci_backend_database_global_engine_ecosystem.php';
if (!is_file($runner)) { fwrite(STDERR, "Nested CI runner missing: {$runner}\n"); exit(2); }
passthru(escapeshellarg(PHP_BINARY) . ' ' . escapeshellarg($runner), $status);
exit($status);
