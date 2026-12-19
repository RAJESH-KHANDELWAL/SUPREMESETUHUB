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

$expectedCounts = [
    'adobe_acrobat_sign_api_ecosystem' => 26,
    'adobe_commerce_api_ecosystem' => 13,
    'adobe_creative_cloud_assets_api_ecosystem' => 49,
    'adobe_experience_platform_api_ecosystem' => 10,
    'adobe_firefly_services_api_ecosystem' => 7,
    'adobe_oauth_identity_ecosystem' => 1,
    'adobe_pdf_services_api_ecosystem' => 9,
    'adobe_video_frameio_api_ecosystem' => 40,
];
$total = 0;
foreach ($expectedCounts as $family => $expectedCount) {
    $path = $apiRoot . '/' . $family . '/api_contract.json';
    if (!is_file($path)) {
        throw new RuntimeException('Missing Adobe API family contract: ' . $family);
    }
    $contract = json_decode((string) file_get_contents($path), true, 512, JSON_THROW_ON_ERROR);
    $actualCount = count($contract['endpoint_catalog'] ?? []);
    $audit = $contract['catalog_audit'] ?? [];
    if (($contract['provider'] ?? null) !== 'adobe'
        || $actualCount !== $expectedCount
        || ($audit['endpoint_count'] ?? null) !== $expectedCount
        || ($audit['completeness'] ?? null) !== 'PARTIAL_NOT_FULL_REFERENCE_ENUMERATION'
        || ($audit['account_entitlement_verified'] ?? true) !== false
        || ($audit['live_connection_verified'] ?? true) !== false) {
        throw new RuntimeException('Adobe API family catalog/audit mismatch: ' . $family);
    }
    $total += $actualCount;
}
if ($total !== 155) {
    throw new RuntimeException('Adobe API endpoint catalog total mismatch.');
}

$expectedDirectories = array_merge(array_keys($expectedCounts), ['adobe_provider_api_ecosystem', 'shared']);
$actualDirectories = array_values(array_filter(
    scandir($apiRoot),
    static fn(string $name): bool => $name !== '.'
        && $name !== '..'
        && !in_array($name, ['__pycache__', '.pytest_cache'], true)
        && is_dir($apiRoot . DIRECTORY_SEPARATOR . $name)
));
sort($expectedDirectories);
sort($actualDirectories);
if ($actualDirectories !== $expectedDirectories) {
    throw new RuntimeException('Adobe API canonical family and provider directory mismatch.');
}

echo "ADOBE API PHP TESTS: PASS (8 families, 155 partial catalog entries)\n";
