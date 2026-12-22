<?php
declare(strict_types=1);
/** Repository-level entry point for the backend Global Dashboard Ecosystem PHP CI runner. */
$root = dirname(__DIR__, 4);
$runner = $root . '/backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_global_dashboard_ecosystem/ci_backend_global_dashboard_ecosystem.php';
if (!is_file($runner)) {
    fwrite(STDERR, "Canonical backend Global Dashboard Ecosystem PHP CI runner is missing.\n");
    exit(2);
}
passthru(escapeshellarg(PHP_BINARY) . ' ' . escapeshellarg($runner), $status);
exit($status);
