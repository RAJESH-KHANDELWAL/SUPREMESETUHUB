<?php
declare(strict_types=1);
/** PHP entry point for all eight Google ecosystem CI suites. */
$runner = __DIR__ . '/ci_google_ecosystem.py';
if (!is_file($runner)) { fwrite(STDERR, "Google ecosystem CI runner is missing.\n"); exit(2); }
$python = getenv('PYTHON') ?: (PHP_OS_FAMILY === 'Windows' ? 'python' : 'python3');
$ecosystem = $argv[1] ?? 'all';
$allowed = ['core','api','engine','provider','storage','server','cloud','database','all'];
if (!in_array($ecosystem, $allowed, true)) {
    fwrite(STDERR, "Usage: php ci_google_ecosystem.php [core|api|engine|provider|storage|server|cloud|database|all]\n");
    exit(2);
}
$process = proc_open([$python, $runner, $ecosystem], [0 => STDIN, 1 => STDOUT, 2 => STDERR], $pipes, dirname(__DIR__));
if (!is_resource($process)) { fwrite(STDERR, "Unable to start Python regression runner.\n"); exit(2); }
$pythonExitCode = proc_close($process);
if ($pythonExitCode !== 0) { exit($pythonExitCode); }

if ($ecosystem === 'all' || $ecosystem === 'core') {
    $phpTests = dirname(__DIR__, 2) . '/test/test_google_ecosystem/php/test_google_ecosystem_php.php';
    if (!is_file($phpTests)) {
        fwrite(STDERR, "Google Ecosystem PHP tests are missing.\n");
        exit(2);
    }
    $phpProcess = proc_open([PHP_BINARY, $phpTests], [0 => STDIN, 1 => STDOUT, 2 => STDERR], $phpPipes, dirname(__DIR__, 2));
    if (!is_resource($phpProcess)) { fwrite(STDERR, "Unable to start Google Ecosystem PHP tests.\n"); exit(2); }
    exit(proc_close($phpProcess));
}
exit(0);
