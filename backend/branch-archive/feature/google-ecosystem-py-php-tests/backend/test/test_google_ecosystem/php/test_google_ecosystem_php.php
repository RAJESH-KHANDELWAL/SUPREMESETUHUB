<?php
declare(strict_types=1);

/**
 * Offline PHP contract checks for the Google Ecosystem entry points.
 * This script intentionally does not contact Google services or require credentials.
 */
$repoRoot = dirname(__DIR__, 4);
$googleRoot = $repoRoot . '/backend/global_ecosystem/google_ecosystem';
$requiredFiles = [
    $googleRoot . '/manager.php',
    $googleRoot . '/google_ecosystem.php',
];

$failed = false;
foreach ($requiredFiles as $file) {
    if (!is_file($file)) {
        fwrite(STDERR, "FAIL: required Google PHP file is missing: {$file}\n");
        $failed = true;
        continue;
    }

    $process = proc_open(
        [PHP_BINARY, '-l', $file],
        [0 => ['pipe', 'r'], 1 => ['pipe', 'w'], 2 => ['pipe', 'w']],
        $pipes,
        $repoRoot
    );
    if (!is_resource($process)) {
        fwrite(STDERR, "FAIL: unable to start PHP lint for {$file}\n");
        $failed = true;
        continue;
    }

    fclose($pipes[0]);
    $stdout = stream_get_contents($pipes[1]);
    $stderr = stream_get_contents($pipes[2]);
    fclose($pipes[1]);
    fclose($pipes[2]);
    $exitCode = proc_close($process);

    if ($exitCode !== 0) {
        fwrite(STDERR, "FAIL: PHP syntax check failed for {$file}\n{$stdout}{$stderr}");
        $failed = true;
    } else {
        fwrite(STDOUT, "PASS: PHP syntax valid: " . basename($file) . "\n");
    }
}

if ($failed) {
    fwrite(STDERR, "GOOGLE ECOSYSTEM PHP TESTS: FAIL\n");
    exit(1);
}

fwrite(STDOUT, "GOOGLE ECOSYSTEM PHP TESTS: PASS\n");
