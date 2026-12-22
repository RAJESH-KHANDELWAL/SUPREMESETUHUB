<?php
declare(strict_types=1);
$runner = dirname(__DIR__, 5) . '/backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_adobe_ecosystem/ci_adobe_provider_ecosystem/ci_adobe_provider_ecosystem.php';
if (!is_file($runner)) { fwrite(STDERR, "Backend Adobe Provider Ecosystem CI runner is missing.\n"); exit(2); }
$process = proc_open([PHP_BINARY, $runner, ...array_slice($argv, 1)], [0 => STDIN, 1 => STDOUT, 2 => STDERR], $pipes, dirname(__DIR__, 3));
if (!is_resource($process)) { fwrite(STDERR, "Unable to start backend Adobe Provider Ecosystem CI entry point.\n"); exit(2); }
exit(proc_close($process));
