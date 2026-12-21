<?php
declare(strict_types=1);

require_once __DIR__ . '/../client.php';

$contract = json_decode((string) file_get_contents(dirname(__DIR__) . '/api_contract.json'), true, 512, JSON_THROW_ON_ERROR);
$providerManager = require dirname(__DIR__, 2) . '/manager.php';
$providerStatus = $providerManager->status();
if (($providerStatus['family_count'] ?? null) !== 10 || ($providerStatus['endpoint_catalog_entries_total'] ?? null) !== 176
    || ($providerStatus['account_entitlements_verified'] ?? null) !== 0) {
    throw new RuntimeException('Adobe provider PHP manager does not reconcile the ten-family catalog.');
}
$manager = require dirname(__DIR__) . '/manager.php';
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
