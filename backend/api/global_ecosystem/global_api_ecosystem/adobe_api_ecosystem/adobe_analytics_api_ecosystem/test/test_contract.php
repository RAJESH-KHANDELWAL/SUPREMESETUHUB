<?php
declare(strict_types=1);

$contractPath = dirname(__DIR__) . '/api_contract.json';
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
