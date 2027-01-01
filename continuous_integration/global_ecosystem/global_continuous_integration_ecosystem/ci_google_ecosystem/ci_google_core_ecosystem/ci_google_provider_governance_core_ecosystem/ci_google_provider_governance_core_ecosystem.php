<?php
declare(strict_types=1);

$root = dirname(__DIR__, 6);
$python = getenv('PYTHON') ?: (PHP_OS_FAMILY === 'Windows' ? 'python' : 'python3');
$validator = $root.'/backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_core_ecosystem/validate_governance.py';
$child = proc_open([$python, $validator, 'provider'], [0 => STDIN, 1 => STDOUT, 2 => STDERR], $pipes, $root);
exit(is_resource($child) ? proc_close($child) : 2);
