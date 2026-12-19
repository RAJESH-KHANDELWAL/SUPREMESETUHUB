<?php
declare(strict_types=1);

/** Central WiFi engine PHP regression suite entry point. */
$repoRoot = dirname(__DIR__, 7);
$packageTest = $repoRoot . '/backend/engine/global_ecosystem/global_engine_ecosystem/global_wifi_engine_ecosystem/test/php/test_manager.php';
if (!is_file($packageTest)) {
    fwrite(STDERR, "WiFi engine PHP package test is missing.\n");
    exit(2);
}
require $packageTest;
