<?php
declare(strict_types=1);

$runner = dirname(__DIR__, 2) . '/ci_adobe_ecosystem.php';
foreach (['provider', 'api', 'provider_governance_core'] as $selected) {
    passthru(escapeshellarg(PHP_BINARY) . ' ' . escapeshellarg($runner) . ' ' . escapeshellarg($selected), $code);
    if ($code !== 0) {
        exit($code);
    }
}
