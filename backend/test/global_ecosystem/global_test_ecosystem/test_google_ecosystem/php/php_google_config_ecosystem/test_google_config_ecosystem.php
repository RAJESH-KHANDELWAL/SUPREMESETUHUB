<?php
declare(strict_types=1);
$source = dirname(__DIR__) . '/legacy_transfer/php_google_config_ecosystem/test_google_config_ecosystem.php';
if (!is_file($source)) { throw new RuntimeException('Canonical Google CONFIG PHP tests are missing: ' . $source); }
require_once $source;
