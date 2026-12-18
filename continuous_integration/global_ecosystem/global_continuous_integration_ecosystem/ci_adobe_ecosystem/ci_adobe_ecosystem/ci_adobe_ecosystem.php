<?php
declare(strict_types=1);

/** Root Adobe CI entry point; delegates to the canonical backend runner. */
$root = dirname(__DIR__, 5);
$runner = $root . '/backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_adobe_ecosystem/ci_adobe_ecosystem/ci_adobe_ecosystem.php';
if (!is_file($runner)) {
    fwrite(STDERR, "Adobe backend CI runner missing.\n");
    exit(2);
}
$command = escapeshellarg(PHP_BINARY) . ' ' . escapeshellarg($runner);
foreach (array_slice($argv, 1) as $argument) {
    $command .= ' ' . escapeshellarg($argument);
}
passthru($command, $status);
exit($status);
