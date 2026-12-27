<?php
declare(strict_types=1);

/** Delegate BACKEND GLOBAL ENGINE PHP CI to the canonical backend-owned runner. */
$root = __DIR__;
while (!is_file($root . '/backend/__init__.py')) {
    $parent = dirname($root);
    if ($parent === $root) {
        fwrite(STDERR, "Repository root not found.\n");
        exit(2);
    }
    $root = $parent;
}

$runner = $root
    . '/backend/continuous_integration/global_ecosystem'
    . '/global_continuous_integration_ecosystem/ci_global_engine_ecosystem'
    . '/ci_global_engine_ecosystem.php';

if (!is_file($runner)) {
    fwrite(STDERR, "Canonical GLOBAL ENGINE PHP CI runner missing: {$runner}\n");
    exit(2);
}

passthru(escapeshellarg(PHP_BINARY) . ' ' . escapeshellarg($runner), $status);
exit($status);
