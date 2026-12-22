<?php
declare(strict_types=1);

/** Central WiFi wifi PHP regression suite entry point. */
$repoRoot = dirname(__DIR__, 7);
$packageTest = $repoRoot . '/backend/wifi/global_ecosystem/global_wifi_ecosystem/test/php/test_manager.php';
if (!is_file($packageTest)) {
    fwrite(STDERR, "WiFi wifi PHP package test is missing.\n");
    exit(2);
}
require $packageTest;
