<?php
declare(strict_types=1);

/** Central WiFi config PHP regression suite entry point. */
$repoRoot = dirname(__DIR__, 7);
$packageTest = $repoRoot . '/backend/config/global_ecosystem/global_config_ecosystem/global_wifi_config_ecosystem/test/php/test_manager.php';
if (!is_file($packageTest)) {
    fwrite(STDERR, "WiFi config PHP package test is missing.\n");
    exit(2);
}
require $packageTest;
