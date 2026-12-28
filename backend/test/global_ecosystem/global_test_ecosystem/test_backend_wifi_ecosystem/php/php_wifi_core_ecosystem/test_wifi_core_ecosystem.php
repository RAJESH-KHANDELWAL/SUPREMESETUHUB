<?php
declare(strict_types=1);

/** Central WiFi core PHP regression suite entry point. */
$repoRoot = dirname(__DIR__, 7);
$packageTest = $repoRoot . '/backend/core/global_ecosystem/global_core_ecosystem/global_wifi_core_ecosystem/test/php/test_manager.php';
if (!is_file($packageTest)) {
    fwrite(STDERR, "WiFi core PHP package test is missing.\n");
    exit(2);
}
require $packageTest;
