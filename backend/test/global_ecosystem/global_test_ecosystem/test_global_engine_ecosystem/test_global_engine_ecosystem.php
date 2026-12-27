<?php
declare(strict_types=1);

/** Structural contract checks for the independent GLOBAL ENGINE ecosystem. */
$backendRoot = dirname(__DIR__, 4);
$engineRoot = $backendRoot . '/engine/global_ecosystem/global_engine_ecosystem';
$requiredFiles = ['__init__.py', 'catalog.py', 'registry.py', 'manager.py', 'engine.py'];
$failures = [];

if (!is_dir($engineRoot)) {
    $failures[] = 'Missing GLOBAL ENGINE root: ' . $engineRoot;
} else {
    foreach ($requiredFiles as $file) {
        if (!is_file($engineRoot . '/' . $file)) {
            $failures[] = 'Missing GLOBAL ENGINE root file: ' . $file;
        }
    }
}

if ($failures !== []) {
    foreach ($failures as $failure) {
        fwrite(STDERR, "FAIL: {$failure}" . PHP_EOL);
    }
    exit(1);
}

echo "GLOBAL ENGINE ecosystem structure contract passed." . PHP_EOL;
