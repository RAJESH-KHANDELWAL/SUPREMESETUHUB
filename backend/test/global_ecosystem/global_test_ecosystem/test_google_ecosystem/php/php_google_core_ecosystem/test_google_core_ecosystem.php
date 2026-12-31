<?php
declare(strict_types=1);

$repoRoot = dirname(__DIR__, 7);
require_once $repoRoot . '/backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem/manager.php';

function expect(bool $condition, string $message): void {
    if (!$condition) { throw new RuntimeException($message); }
}

$hierarchy = GoogleCoreManager::providerHierarchy();
expect(($hierarchy['provider'] ?? null) === 'Google', 'Core provider must be Google.');
expect(($hierarchy['core_ecosystem'] ?? null) === 'GOOGLE CORE ECOSYSTEM', 'Core ecosystem identity mismatch.');
$payload = [
    'success' => true,
    'ecosystem_id' => 'GOOGLE-CORE-ECOSYSTEM',
    'status' => 'CATALOG_READY',
    'live_connection_verified' => false,
    'metadata' => ['api_key' => 'must-not-leak', 'catalog_count' => 23],
];
$normalized = GoogleCoreManager::normalizeResult($payload);
expect(!isset($normalized['metadata']['api_key']), 'Sensitive metadata must be removed recursively.');
expect(GoogleCoreManager::isLiveConnectionVerified($normalized) === false, 'Metadata must not claim live connectivity.');
$json = GoogleCoreManager::normalizeJson(json_encode($payload, JSON_THROW_ON_ERROR));
expect(is_string($json) && $json !== '', 'Core JSON normalization must return JSON.');
echo "GOOGLE CORE PHP TESTS: PASS\n";

$core = $repoRoot . '/' . $hierarchy['core_path'];
$catalog = require $core . '/official_directory_catalog.php';
expect($catalog['count'] === 109, 'The product directory must cover the 109 unique display names.');
$cloud = require $core . '/google_cloud_official_catalog.php';
expect($cloud['count'] === 181, 'Cloud quick reference entry count mismatch.');
foreach (glob($core . '/google_*_core_ecosystem/product_manifest.json') as $file) {
    $manifest = json_decode(file_get_contents($file), true, 512, JSON_THROW_ON_ERROR);
    if (!isset($manifest['canonical_slug'])) {
        continue;
    }
    $manager = dirname($file) . '/manager.php';
    $before = get_declared_classes();
    $record = require $manager;
    $classes = array_values(array_diff(get_declared_classes(), $before));
    expect(count($classes) > 0, "No PHP metadata manager in $manager");
    $status = $classes[0]::status();
    expect($status['product_id'] === $manifest['product_id'], $manager);
    expect($status['package_id'] === $manifest['core_package_id'], $manager);
    expect($status['product'] === $manifest['display_name'], $manager);
    expect($status['live_connection_verified'] === false, $manager);
    if ($manifest['product_id'] === 'google_messages') {
        expect($record['product_id'] === $manifest['product_id'], $manager);
    }
    if (isset($status['core_folder'])) {
        expect($status['core_folder'] === basename(dirname($file)), $manager);
        expect($classes[0]::capabilities()['declared'] === [], $manager);
    }
}
echo "Google directory and product contracts passed.\n";
