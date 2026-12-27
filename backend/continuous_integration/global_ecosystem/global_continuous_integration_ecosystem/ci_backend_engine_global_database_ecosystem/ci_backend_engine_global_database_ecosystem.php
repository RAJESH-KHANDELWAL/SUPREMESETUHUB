<?php
declare(strict_types=1);
/** BACKEND ENGINE GLOBAL DATABASE ECOSYSTEM CI entry point. */
$runner = __DIR__ . '/ci_backend_engine_global_database_ecosystem/ci_backend_engine_global_database_ecosystem.php';
if (!is_file($runner)) { fwrite(STDERR, "Nested CI runner missing: {$runner}\n"); exit(2); }
passthru(escapeshellarg(PHP_BINARY) . ' ' . escapeshellarg($runner), $status);
exit($status);
