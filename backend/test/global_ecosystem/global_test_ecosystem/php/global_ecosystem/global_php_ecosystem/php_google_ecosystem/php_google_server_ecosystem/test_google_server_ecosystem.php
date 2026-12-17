<?php
declare(strict_types=1);

$repoRoot = dirname(__DIR__, 6);
$legacyManager = $repoRoot . '/backend/global_ecosystem/google_ecosystem/google_server_ecosystem/manager.php';
if (!is_file($legacyManager)) { fwrite(STDERR, "Google SERVER legacy metadata manager.php is missing\n"); exit(1); }
ob_start();
require $legacyManager;
$output = ob_get_clean();
$result = json_decode($output === false ? '' : $output, true);
if (!is_array($result)) { fwrite(STDERR, "Google SERVER legacy manager returned invalid JSON\n"); exit(1); }
if (($result['layer'] ?? null) !== 'SERVER' || ($result['status'] ?? null) !== 'metadata_index_ready') {
    fwrite(STDERR, "Google SERVER legacy manager contract mismatch\n"); exit(1);
}
if (($result['live_google_connection_verified'] ?? true) !== false) {
    fwrite(STDERR, "Google SERVER must not claim live connectivity\n"); exit(1);
}
foreach (($result['required_files'] ?? []) as $present) {
    if ($present !== true) { fwrite(STDERR, "Google SERVER legacy required package file is missing\n"); exit(1); }
}

$productManager = $repoRoot . '/backend/server/global_ecosystem/global_server_ecosystem/google_server_ecosystem/manager.php';
if (!is_file($productManager)) { fwrite(STDERR, "Google SERVER product manager.php is missing\n"); exit(1); }
require_once $productManager;
$packageStatus = GoogleServerEcosystemManager::status();
$indexPath = dirname($productManager) . '/product_ecosystem_index.json';
$index = json_decode((string) file_get_contents($indexPath), true, 512, JSON_THROW_ON_ERROR);
$products = $index['product_ecosystems'] ?? [];
$folderCount = count(glob(dirname($productManager) . '/google_*_server_ecosystem', GLOB_ONLYDIR) ?: []);
$verifiedCount = count(array_filter($products, static fn(array $row): bool =>
    ($row['technical_mapping_status'] ?? null) === 'VERIFIED'
));
$expected = [
    'product_server_ecosystem_count' => $folderCount,
    'product_index_count' => $index['layer_package_count'] ?? count($products),
    'official_directory_match_count' => $index['official_directory_match_count'] ?? 0,
    'technical_mapping_verified_count' => $verifiedCount,
];
foreach ($expected as $key => $value) {
    if (($packageStatus[$key] ?? null) !== $value) {
        fwrite(STDERR, "Google SERVER product manager parity mismatch: {$key}\n"); exit(1);
    }
}
if (($packageStatus['live_connection_verified'] ?? true) !== false ||
    ($packageStatus['cloud_resources_created'] ?? null) !== 0 ||
    ($packageStatus['deployments_performed'] ?? null) !== 0) {
    fwrite(STDERR, "Google SERVER product manager must remain read-only/offline\n"); exit(1);
}
echo "GOOGLE SERVER PHP REGRESSION: PASS (legacy metadata + product manager parity)\n";
