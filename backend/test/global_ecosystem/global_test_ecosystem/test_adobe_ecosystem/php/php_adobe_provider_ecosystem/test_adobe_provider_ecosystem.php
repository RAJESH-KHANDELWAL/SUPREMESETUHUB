<?php
declare(strict_types=1);

/* Adobe Provider Ecosystem PHP regression-test entry point.
 * Reuses the canonical Adobe Provider API registry contract suite.
 */
$root = dirname(__DIR__, 7);
$source = $root . '/backend/test/global_ecosystem/global_test_ecosystem/test_adobe_ecosystem/php/php_adobe_provider_api_ecosystem/test_adobe_provider_api_ecosystem.php';
if (!is_file($source)) {
    throw new RuntimeException('Canonical Adobe Provider API PHP tests are missing: ' . $source);
}
require_once $source;
