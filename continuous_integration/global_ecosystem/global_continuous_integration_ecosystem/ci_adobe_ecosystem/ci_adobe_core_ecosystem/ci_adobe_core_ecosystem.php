<?php
declare(strict_types=1);
/** Root Adobe CORE CI entry point; delegates to backend. */
$root = dirname(__DIR__, 5);
$runner = $root . '/backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_adobe_ecosystem/ci_adobe_core_ecosystem/ci_adobe_core_ecosystem.php';
if (!is_file($runner)) { fwrite(STDERR, "Missing backend Adobe CORE CI runner.\n"); exit(2); }
passthru(escapeshellarg(PHP_BINARY) . ' ' . escapeshellarg($runner), $status);
exit($status);
