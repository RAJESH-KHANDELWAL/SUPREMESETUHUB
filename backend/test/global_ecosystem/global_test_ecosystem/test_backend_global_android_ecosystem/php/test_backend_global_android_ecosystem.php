<?php
declare(strict_types=1);

/** Structural smoke test for ANDROID ecosystem CI entry points. */
$root = getcwd();
foreach (['backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_global_android_ecosystem/ci_backend_global_android_ecosystem.py', 'backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_backend_global_android_ecosystem/ci_backend_global_android_ecosystem.php'] as $relative) {
    $path = $root . DIRECTORY_SEPARATOR . str_replace('/', DIRECTORY_SEPARATOR, $relative);
    if (!is_file($path)) {
        fwrite(STDERR, "Missing CI entry point: {$relative}\n");
        exit(1);
    }
}
fwrite(STDOUT, "ANDROID ecosystem structural test: OK\n");

/** PHP structural tests for Backend Global Android Ecosystem. */

$root = dirname(__DIR__, 6);
$managerPath = $root . '/backend/android/global_ecosystem/global_android_ecosystem/manager.py';
$readmePath = $root . '/backend/android/global_ecosystem/global_android_ecosystem/README.md';

foreach (['Backend Android manager' => $managerPath, 'Backend Android README' => $readmePath] as $label => $path) {
    if (!is_file($path)) {
        fwrite(STDERR, "FAIL: Missing {$label}: {$path}\n");
        exit(1);
    }
}

$source = file_get_contents($managerPath);
if ($source === false) {
    fwrite(STDERR, "FAIL: Cannot read Backend Android manager\n");
    exit(1);
}

$checks = [
    '/class\s+GlobalAndroidEcosystemManager\b/' => 'Backend manager class',
    '/def\s+get_manager\s*\(/' => 'Backend manager factory',
    '/STRUCTURE_READY/' => 'Backend structure status',
];

foreach ($checks as $pattern => $label) {
    if (preg_match($pattern, $source) !== 1) {
        fwrite(STDERR, "FAIL: Missing {$label}\n");
        exit(1);
    }
}

echo "Backend Global Android Ecosystem PHP tests passed.\n";
