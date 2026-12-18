<?php
declare(strict_types=1);
$root = dirname(__DIR__, 7);
$source = $root . '/backend/test/global_ecosystem/global_test_ecosystem/php/global_ecosystem/global_php_ecosystem/php_google_ecosystem/php_google_integration_ecosystem/test_google_integration_ecosystem.php';
if (!is_file($source)) { throw new RuntimeException('Canonical Google INTEGRATION PHP tests are missing: ' . $source); }
require_once $source;
