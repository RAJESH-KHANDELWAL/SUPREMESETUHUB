<?php
declare(strict_types=1);

/* Compatibility entry point to the canonical Adobe Provider PHP test. */
$repositoryRoot = dirname(__DIR__, 7);
$canonicalTest = $repositoryRoot . '/backend/test/global_ecosystem/global_test_ecosystem/php/global_ecosystem/global_php_ecosystem/php_adobe_ecosystem/php_adobe_provider_ecosystem/test_adobe_provider_ecosystem.php';
if (!is_file($canonicalTest)) {
    throw new RuntimeException('Canonical Adobe Provider PHP test is missing: ' . $canonicalTest);
}
require_once $canonicalTest;
