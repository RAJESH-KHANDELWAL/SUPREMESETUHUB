<?php
declare(strict_types=1);
$root = dirname(__DIR__, 7);
require_once $root . '/backend/api/global_ecosystem/global_api_ecosystem/adobe_api_ecosystem/official_api_reference_catalog.php';
$catalog = AdobeExperiencePlatformApiCatalog::getCatalog();
if (count($catalog) !== 26) { throw new RuntimeException('Adobe API catalog count mismatch.'); }
foreach ($catalog as $item) {
    if (($item['vendor'] ?? null) !== 'Adobe' || ($item['live_connection_verified'] ?? true) !== false || ($item['authentication_configured'] ?? true) !== false) {
        throw new RuntimeException('Adobe API catalog status mismatch.');
    }
}
echo "ADOBE API PHP TESTS: PASS\n";
