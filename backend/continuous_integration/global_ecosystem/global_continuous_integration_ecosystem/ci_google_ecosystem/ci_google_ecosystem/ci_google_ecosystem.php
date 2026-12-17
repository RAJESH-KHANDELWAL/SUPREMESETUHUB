<?php
declare(strict_types=1);
/** PHP entry point for Google Ecosystem Python and PHP regression suites. */
$root = dirname(__DIR__, 6);
$pythonRunner = __DIR__ . '/ci_google_ecosystem.py';
$phpTests = $root . '/backend/test/global_ecosystem/global_test_ecosystem/php/global_ecosystem/global_php_ecosystem/php_google_ecosystem/php_google_ecosystem.php';
$python = getenv('PYTHON') ?: (PHP_OS_FAMILY === 'Windows' ? 'python' : 'python3');
$ecosystem = $argv[1] ?? 'all';
$allowed = ['core','api','engine','provider','storage','server','cloud','database','config','integration','dns','monitoring','model','new','google','php','all'];
if (!in_array($ecosystem, $allowed, true)) {
    fwrite(STDERR, "Usage: php ci_google_ecosystem.php [" . implode('|', $allowed) . "]\n");
    exit(2);
}
if (!is_file($pythonRunner) || !is_file($phpTests)) {
    fwrite(STDERR, "Google Ecosystem CI runner or PHP test suite is missing.\n");
    exit(2);
}
if (in_array($ecosystem, ['google', 'php', 'all'], true)) {
    $process = proc_open([PHP_BINARY, $phpTests], [0 => STDIN, 1 => STDOUT, 2 => STDERR], $pipes, $root);
    if (!is_resource($process)) {
        fwrite(STDERR, "Unable to start Google Ecosystem PHP tests.\n");
        exit(2);
    }
    $status = proc_close($process);
    if ($status !== 0) exit($status);
}
if ($ecosystem === 'php') {
    echo "GOOGLE ECOSYSTEM PHP CI: PASS\n";
    exit(0);
}
$process = proc_open([$python, $pythonRunner, $ecosystem], [0 => STDIN, 1 => STDOUT, 2 => STDERR], $pipes, $root);
if (!is_resource($process)) {
    fwrite(STDERR, "Unable to start Python regression runner.\n");
    exit(2);
}
exit(proc_close($process));
