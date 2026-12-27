<?php
declare(strict_types=1);

/** Structural contract checks for ENGINE provider package discovery. */
$backendRoot = dirname(__DIR__, 4);
$engineRoot = $backendRoot . '/engine/global_ecosystem/global_engine_ecosystem';
$failures = [];
$providerModules = [];

if (!is_dir($engineRoot)) {
    $failures[] = 'Missing GLOBAL ENGINE root: ' . $engineRoot;
} else {
    $iterator = new RecursiveIteratorIterator(
        new RecursiveDirectoryIterator($engineRoot, FilesystemIterator::SKIP_DOTS)
    );

    foreach ($iterator as $entry) {
        if (!$entry->isFile() || $entry->getFilename() !== 'engine.py') {
            continue;
        }

        $moduleDirectory = $entry->getPath();
        if ($moduleDirectory === $engineRoot) {
            continue;
        }
        $providerModules[] = $moduleDirectory;

        $current = $moduleDirectory;
        while ($current !== $engineRoot && str_starts_with($current, $engineRoot . DIRECTORY_SEPARATOR)) {
            if (!is_file($current . DIRECTORY_SEPARATOR . '__init__.py')) {
                $failures[] = 'Missing package initializer: ' . $current . '/__init__.py';
            }
            $current = dirname($current);
        }
    }

    if ($providerModules === []) {
        $failures[] = 'No provider engine.py modules were discovered.';
    }
}

if ($failures !== []) {
    foreach (array_unique($failures) as $failure) {
        fwrite(STDERR, "FAIL: {$failure}" . PHP_EOL);
    }
    exit(1);
}

echo 'ENGINE provider package structure passed (' . count($providerModules) . " engine.py modules)." . PHP_EOL;
