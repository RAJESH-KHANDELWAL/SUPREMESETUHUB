<?php
declare(strict_types=1);

/** Central WiFi provider PHP regression suite entry point. */
$repoRoot = dirname(__DIR__, 7);
$packageTest = $repoRoot . '/backend/provider/global_ecosystem/global_provider_ecosystem/global_wifi_provider_ecosystem/test/php/test_manager.php';
if (!is_file($packageTest)) {
    fwrite(STDERR, "WiFi provider PHP package test is missing.\n");
    exit(2);
}
require $packageTest;
