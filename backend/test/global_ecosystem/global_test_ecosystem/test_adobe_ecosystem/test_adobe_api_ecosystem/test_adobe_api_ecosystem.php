<?php
declare(strict_types=1);

$root = dirname(__DIR__, 6);
require_once $root . '/backend/api/global_ecosystem/global_api_ecosystem/adobe_api_ecosystem/official_api_reference_catalog.php';
require_once $root . '/backend/api/global_ecosystem/global_api_ecosystem/adobe_api_ecosystem/shared/auth.php';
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
    'adobe_analytics_api_ecosystem' => 7,
    'adobe_acrobat_sign_api_ecosystem' => 26,
    'adobe_commerce_api_ecosystem' => 13,
    'adobe_creative_cloud_assets_api_ecosystem' => 49,
    'adobe_experience_platform_api_ecosystem' => 10,
    'adobe_firefly_services_api_ecosystem' => 7,
    'adobe_oauth_identity_ecosystem' => 1,
    'adobe_pdf_services_api_ecosystem' => 9,
    'adobe_video_frameio_api_ecosystem' => 40,
    'adobe_stock_api_ecosystem' => 14,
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
if ($total !== 176) {
    throw new RuntimeException('Adobe API endpoint catalog total mismatch.');
}


$inventoryPath = $apiRoot . '/official_api_catalog_inventory.json';
$inventory = json_decode((string) file_get_contents($inventoryPath), true, 512, JSON_THROW_ON_ERROR);
$scope = $inventory['current_repository_scope'] ?? [];
$pending = $inventory['confirmed_additional_api_reference_surfaces'] ?? [];
if (($scope['selected_api_families'] ?? null) !== 10
    || ($scope['recorded_endpoint_entries'] ?? null) !== 176
    || ($scope['confirmed_additional_api_reference_surfaces_total'] ?? null) !== 10
    || ($scope['confirmed_additional_api_reference_surfaces_not_yet_integrated'] ?? null) !== 9
    || ($scope['confirmed_additional_api_reference_surfaces_end_of_life'] ?? null) !== 1
    || count($pending) !== 10) {
    throw new RuntimeException('Adobe API discovery inventory counts are inconsistent.');
}
$pendingNames = array_column($pending, 'name');
if (in_array('Adobe Stock API', $pendingNames, true)) {
    throw new RuntimeException('Integrated Adobe Stock API must not remain in the pending discovery list.');
}
$lightroom = null;
foreach ($pending as $item) {
    if (($item['name'] ?? null) === 'Adobe Lightroom API') {
        $lightroom = $item;
        break;
    }
}
if (($lightroom['lifecycle_status'] ?? null) !== 'END_OF_LIFE'
    || ($lightroom['status'] ?? null) !== 'END_OF_LIFE_2026-07-31_DO_NOT_CREATE_NEW_INTEGRATION') {
    throw new RuntimeException('Adobe Lightroom API end-of-life status is not correctly recorded.');
}

$firefly = json_decode((string) file_get_contents($apiRoot . '/adobe_firefly_services_api_ecosystem/api_contract.json'), true, 512, JSON_THROW_ON_ERROR);
$backgroundStatus = null;
$photoshopStatus = null;
foreach ($firefly['endpoint_catalog'] ?? [] as $endpoint) {
    if (($endpoint['operation'] ?? null) === 'Poll background removal job') $backgroundStatus = $endpoint;
    if (($endpoint['operation'] ?? null) === 'Get asynchronous job status') $photoshopStatus = $endpoint;
}
if (($backgroundStatus['base_url'] ?? null) !== 'https://image.adobe.io'
    || ($photoshopStatus['base_url'] ?? null) !== 'https://photoshop-api.adobe.io') {
    throw new RuntimeException('Firefly/Photoshop status operations must retain their distinct official hosts.');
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


$oauthCalls = 0;
$oauthNow = 1000;
$oauthPayload = '';
$oauthProvider = new \Adobe\Shared\AdobeOAuthServerToServerTokenProvider(
    'test-client',
    'test-secret',
    'openid, AdobeID',
    60,
    static function (string $url, string $payload) use (&$oauthCalls, &$oauthPayload): array {
        if ($url !== 'https://ims-na1.adobelogin.com/ims/token/v3') {
            throw new RuntimeException('Unexpected Adobe IMS token URL.');
        }
        $oauthCalls++;
        $oauthPayload = $payload;
        return [
            'status' => 200,
            'body' => json_encode([
                'access_token' => 'offline-test-token-' . $oauthCalls,
                'token_type' => 'bearer',
                'expires_in' => 120,
            ], JSON_THROW_ON_ERROR),
        ];
    },
    static function () use (&$oauthNow): int {
        return $oauthNow;
    }
);
if ($oauthProvider->getAccessToken() !== 'offline-test-token-1'
    || $oauthProvider->getAccessToken() !== 'offline-test-token-1'
    || $oauthCalls !== 1
    || !str_contains($oauthPayload, 'grant_type=client_credentials')
    || !str_contains($oauthPayload, 'scope=openid%2CAdobeID')) {
    throw new RuntimeException('Adobe OAuth token caching or form payload test failed.');
}
$oauthNow += 61;
if ($oauthProvider->getAccessToken() !== 'offline-test-token-2' || $oauthCalls !== 2) {
    throw new RuntimeException('Adobe OAuth token expiry renewal test failed.');
}

echo "ADOBE API PHP TESTS: PASS (10 families, 176 partial catalog entries)\n";

$familyRoot = $apiRoot . '/adobe_analytics_api_ecosystem';
$contractPath = $familyRoot . '/api_contract.json';
$data = json_decode((string) file_get_contents($contractPath), true, 512, JSON_THROW_ON_ERROR);
if (($data['provider'] ?? null) !== 'adobe' || ($data['api_version'] ?? null) !== '2.0') {
    throw new RuntimeException('Adobe Analytics contract identity/version mismatch.');
}
$endpoints = $data['endpoint_catalog'] ?? null;
if (!is_array($endpoints) || count($endpoints) !== ($data['endpoint_catalog_count'] ?? null)
    || count($endpoints) !== ($data['catalog_audit']['endpoint_count'] ?? null)) {
    throw new RuntimeException('Adobe Analytics endpoint counts do not match.');
}
if (($data['live_connection_verified'] ?? true) !== false
    || ($data['entitlement_verified'] ?? true) !== false) {
    throw new RuntimeException('Adobe Analytics readiness must remain unverified.');
}
foreach ($endpoints as $endpoint) {
    if (!in_array($endpoint['method'] ?? null, ['GET', 'POST', 'PUT', 'PATCH', 'DELETE'], true)
        || !str_starts_with((string) ($endpoint['path'] ?? ''), '/')
        || !str_starts_with((string) ($endpoint['source_url'] ?? ''), 'https://developer.adobe.com/analytics-apis/')
        || ($endpoint['verified_against_official_docs'] ?? false) !== true) {
        throw new RuntimeException('Invalid or untraceable Analytics endpoint record.');
    }
}
echo "ADOBE ANALYTICS API 2.0 PHP CONTRACT: PASS (" . count($endpoints) . " endpoints)\n";

$familyRoot = $apiRoot . '/adobe_stock_api_ecosystem';
require_once $familyRoot . '/client.php';

$contract = json_decode((string) file_get_contents($familyRoot . '/api_contract.json'), true, 512, JSON_THROW_ON_ERROR);
$providerManager = require $apiRoot . '/manager.php';
$providerStatus = $providerManager->status();
if (($providerStatus['family_count'] ?? null) !== 10 || ($providerStatus['endpoint_catalog_entries_total'] ?? null) !== 176
    || ($providerStatus['account_entitlements_verified'] ?? null) !== 0) {
    throw new RuntimeException('Adobe provider PHP manager does not reconcile the ten-family catalog.');
}
$manager = require $familyRoot . '/manager.php';
$managerStatus = $manager->status();
if (($managerStatus['success'] ?? false) !== true || ($managerStatus['endpoint_catalog_count'] ?? null) !== 14
    || $manager->isImplementable() !== false) {
    throw new RuntimeException('Adobe Stock PHP manager readiness test failed.');
}
if (count($contract['endpoint_catalog'] ?? []) !== ($contract['endpoint_catalog_count'] ?? null)) {
    throw new RuntimeException('Adobe Stock endpoint catalog count mismatch.');
}
$captured = [];
$transport = static function (string $url, string $method, array $headers, ?string $body, int $timeout) use (&$captured): array {
    $captured = compact('url', 'method', 'headers', 'body', 'timeout');
    return ['status' => 200, 'headers' => ['Content-Type: application/json'], 'body' => '{"ok":true}'];
};
$client = new AdobeStockClient('test-key', 'test-product', null, null, 20, $transport);
$result = $client->requestOperation('search_files_get', [], ['search_parameters' => 'tree']);
if (($result['body']['ok'] ?? false) !== true || $captured['method'] !== 'GET') {
    throw new RuntimeException('Adobe Stock unauthenticated search request contract failed.');
}
$headers = implode("\n", $captured['headers']);
if (!str_contains($headers, 'x-api-key: test-key') || !str_contains($headers, 'x-Product: test-product')
    || str_contains(strtolower($headers), 'authorization:')) {
    throw new RuntimeException('Adobe Stock search header policy failed.');
}
$tokenCalls = 0;
$tokenProvider = static function () use (&$tokenCalls): string { $tokenCalls++; return 'mock-token'; };
$client = new AdobeStockClient('test-key', 'test-product', $tokenProvider, null, 20, $transport);
$client->requestOperation('content_license_get', [], ['content_id' => '123']);
if ($tokenCalls !== 1 || !str_contains(implode("\n", $captured['headers']), 'Authorization: Bearer mock-token')) {
    throw new RuntimeException('Adobe Stock licensing bearer-token policy failed.');
}
$client->requestOperation('licensed_asset_download_get', [], [], null, null, null, false,
    'https://stock.adobe.com/Rest/Libraries/Download/123/1');
if (!str_contains($captured['url'], 'token=mock-token') || str_contains(strtolower(implode("\n", $captured['headers'])), 'authorization:')) {
    throw new RuntimeException('Adobe Stock download token-query policy failed.');
}
echo "ADOBE STOCK API PHP CLIENT CONTRACT: PASS\n";
