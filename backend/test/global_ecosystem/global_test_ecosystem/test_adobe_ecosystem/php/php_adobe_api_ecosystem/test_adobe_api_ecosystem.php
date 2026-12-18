<?php
declare(strict_types=1);

$root = dirname(__DIR__, 7);
require_once $root . '/backend/api/global_ecosystem/global_api_ecosystem/adobe_api_ecosystem/official_api_reference_catalog.php';
$apiRoot = $root . '/backend/api/global_ecosystem/global_api_ecosystem/adobe_api_ecosystem';

$catalog = AdobeExperiencePlatformApiCatalog::getCatalog();
if (count($catalog) !== 26) {
    throw new RuntimeException('Adobe API reference catalog count mismatch.');
}
foreach ($catalog as $item) {
    if (($item['vendor'] ?? null) !== 'Adobe'
        || ($item['live_connection_verified'] ?? true) !== false
        || ($item['authentication_configured'] ?? true) !== false
        || !str_starts_with((string) ($item['source_url'] ?? ''), 'https://developer.adobe.com/')) {
        throw new RuntimeException('Adobe API catalog source/status mismatch.');
    }
}

$expected = [
    'adobe_acrobat_sign_api_ecosystem',
    'adobe_commerce_api_ecosystem',
    'adobe_creative_cloud_assets_api_ecosystem',
    'adobe_experience_platform_api_ecosystem',
    'adobe_firefly_services_api_ecosystem',
    'adobe_oauth_identity_ecosystem',
    'adobe_pdf_services_api_ecosystem',
    'adobe_video_frameio_api_ecosystem',
    'adobe_provider_api_ecosystem',
    'shared',
];
$actual = array_values(array_filter(
    scandir($apiRoot),
    static fn(string $name): bool => $name !== '.' && $name !== '..' && is_dir($apiRoot . DIRECTORY_SEPARATOR . $name)
));
sort($expected);
sort($actual);
if ($actual !== $expected) {
    throw new RuntimeException('Adobe API canonical family and provider directory mismatch.');
}

echo "ADOBE API PHP TESTS: PASS\n";
