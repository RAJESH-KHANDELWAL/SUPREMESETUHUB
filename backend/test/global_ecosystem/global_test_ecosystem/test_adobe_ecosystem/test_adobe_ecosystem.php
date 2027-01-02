<?php
declare(strict_types=1);

$suites = ['core', 'api', 'engine', 'database', 'provider', 'storage', 'cloud', 'configuration', 'dns', 'integration', 'model', 'monitoring', 'server', 'master_governance_core', 'provider_governance_core'];
$selected = $argv[1] ?? 'all';
if ($selected !== 'all' && !in_array($selected, $suites, true)) {
    fwrite(STDERR, "Unknown Adobe suite $selected\n");
    exit(2);
}

$targets = $selected === 'all' ? $suites : [$selected];
$failures = 0;
foreach ($targets as $suite) {
    $name = "test_adobe_{$suite}_ecosystem";
    $base = str_ends_with($suite, '_governance_core') ? __DIR__ . '/test_adobe_core_ecosystem' : __DIR__;
    $file = $base . "/$name/$name.php";
    if (!is_file($file)) {
        fwrite(STDERR, "Missing Adobe suite $file\n");
        exit(2);
    }
    passthru(escapeshellarg(PHP_BINARY) . ' ' . escapeshellarg($file), $status);
    if ($status !== 0) {
        ++$failures;
    }
}
printf("Adobe PHP suites: %d, failures: %d\n", count($targets), $failures);
exit($failures ? 1 : 0);
