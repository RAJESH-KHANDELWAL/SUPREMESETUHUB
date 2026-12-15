<?php
declare(strict_types=1);
require_once __DIR__ . '/manager.php';

function assertGoogleProviderApi(bool $condition, string $message): void
{
    if (!$condition) {
        fwrite(STDERR, "GOOGLE PROVIDER API TEST FAILED: {$message}\n");
        exit(1);
    }
}

$status = GoogleProviderAPIManager::status();
assertGoogleProviderApi(($status['provider'] ?? null) === 'Google', 'provider must be Google');
assertGoogleProviderApi(($status['data_policy'] ?? null) === 'GOOGLE_OFFICIAL_PUBLIC_DATA_ONLY', 'official-only policy must be explicit');
assertGoogleProviderApi(($status['network_request_performed'] ?? null) === false, 'status must not make a network request');
assertGoogleProviderApi(($status['live_product_api_connection_verified'] ?? null) === false, 'must not claim live product API access');

$payload = ['items' => [[
    'id' => 'drive:v3',
    'name' => 'drive',
    'version' => 'v3',
    'title' => 'Drive API',
    'discoveryRestUrl' => 'https://www.googleapis.com/discovery/v1/apis/drive/v3/rest',
    'documentationLink' => 'https://developers.google.com/drive/api',
    'preferred' => true
]]];
$rows = GoogleProviderAPIManager::normalizeDirectory($payload);
assertGoogleProviderApi(count($rows) === 1, 'one official directory entry should normalize');
assertGoogleProviderApi($rows[0]['api_id'] === 'drive:v3', 'API ID must be preserved');
assertGoogleProviderApi($rows[0]['version'] === 'v3', 'API version must be preserved');
assertGoogleProviderApi($rows[0]['verification_status'] === 'OFFICIAL_DIRECTORY_ENTRY', 'official directory status must be explicit');
assertGoogleProviderApi($rows[0]['live_connection_verified'] === false, 'directory metadata is not live product connectivity');

$duplicate = ['id' => 'drive:v3', 'name' => 'drive', 'version' => 'v3'];
assertGoogleProviderApi(count(GoogleProviderAPIManager::normalizeDirectory(['items' => [$duplicate, $duplicate]])) === 1, 'duplicate IDs should be removed');

echo "GOOGLE PROVIDER API PHP CONTRACT: PASS\n";
