<?php
declare(strict_types=1);

/** Offline contract tests for the Adobe Provider Ecosystem. */
$repositoryRoot = dirname(__DIR__, 9);
$registryPath = $repositoryRoot . '/backend/api/global_ecosystem/global_api_ecosystem/adobe_api_ecosystem/adobe_provider_api_ecosystem/official_sources.json';
if (!is_file($registryPath)) {
    throw new RuntimeException('Adobe provider official source registry is missing.');
}
$data = json_decode((string) file_get_contents($registryPath), true, 512, JSON_THROW_ON_ERROR);
if (($data['provider'] ?? null) !== 'Adobe' || ($data['classification'] ?? null) !== 'adobe_owned_public_api_catalog_metadata_only') {
    throw new RuntimeException('Invalid Adobe provider classification.');
}
$sources = $data['sources'] ?? null;
if (!is_array($sources) || $sources === []) {
    throw new RuntimeException('Official Adobe sources must be non-empty.');
}
$required = [
    'adobe_developer_api_catalog',
    'adobe_developer_console_api_services',
    'adobe_experience_platform_api_reference',
    'adobe_authentication_guide',
    'adobe_oauth_server_to_server',
    'adobe_user_oauth',
    'adobe_api_key_authentication',
    'adobe_developer_services_overview',
    'adobe_analytics_api_2_0',
];
$ids = [];
$byId = [];
foreach ($sources as $source) {
    $id = $source['source_id'] ?? '';
    if (!is_string($id) || $id === '' || isset($byId[$id])) {
        throw new RuntimeException('Adobe source IDs must be unique and non-empty.');
    }
    $ids[] = $id;
    $byId[$id] = $source;
    if (($source['owner'] ?? null) !== 'Adobe' || trim((string) ($source['scope'] ?? '')) === '') {
        throw new RuntimeException('Every source must have Adobe ownership and a non-empty scope.');
    }
    foreach (['url', 'documentation_url'] as $field) {
        $url = (string) ($source[$field] ?? '');
        $host = strtolower((string) parse_url($url, PHP_URL_HOST));
        if (parse_url($url, PHP_URL_SCHEME) !== 'https' || !($host === 'adobe.com' || str_ends_with($host, '.adobe.com'))) {
            throw new RuntimeException('Unsafe or non-Adobe source: ' . $url);
        }
    }
}
if (array_diff($required, $ids) !== []) {
    throw new RuntimeException('Required official Adobe API sources are missing.');
}
$canonicalUrls = [
    'adobe_api_key_authentication' => 'https://developer.adobe.com/developer-console/docs/guides/authentication/APIKeyAuthentication/',
    'adobe_user_oauth' => 'https://developer.adobe.com/developer-console/docs/guides/authentication/UserAuthentication/',
    'adobe_oauth_server_to_server' => 'https://developer.adobe.com/developer-console/docs/guides/authentication/ServerToServerAuthentication/',
];
foreach ($canonicalUrls as $id => $url) {
    if (($byId[$id]['url'] ?? null) !== $url) {
        throw new RuntimeException('Canonical Adobe authentication URL mismatch: ' . $id);
    }
}
$rules = strtolower(implode(' ', $data['evidence_rules'] ?? []));
$scope = strtolower((string) ($data['catalog_scope'] ?? ''));
if (!str_contains($scope, 'not a complete machine-readable inventory') || !str_contains($rules, 'not proof of entitlement') || !str_contains($rules, 'live-tested connectivity')) {
    throw new RuntimeException('Provider evidence limitations missing.');
}
require_once $repositoryRoot . '/backend/api/global_ecosystem/global_api_ecosystem/adobe_api_ecosystem/adobe_provider_api_ecosystem/manager.php';
$status = AdobeProviderAPIManager::status();
if (($status['provider'] ?? null) !== 'Adobe'
    || ($status['data_policy'] ?? null) !== 'ADOBE_OFFICIAL_PUBLIC_DATA_ONLY'
    || ($status['network_request_performed'] ?? true) !== false
    || ($status['live_api_connection_verified'] ?? true) !== false) {
    throw new RuntimeException('Adobe provider manager metadata boundary is invalid.');
}
if (count(AdobeProviderAPIManager::listOfficialSources()) !== 9) {
    throw new RuntimeException('Adobe provider manager did not load all nine official source records.');
}
echo 'ADOBE PROVIDER ECOSYSTEM PHP TESTS: PASS (' . count($sources) . " official sources)\n";
