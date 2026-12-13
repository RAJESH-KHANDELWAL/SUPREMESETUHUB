<?php
declare(strict_types=1);

/** Offline contract tests for the top-level Google Ecosystem PHP layer. */
$root = dirname(__DIR__, 4);
$managerPath = $root . '/backend/global_ecosystem/google_ecosystem/manager.php';
$clientPath = $root . '/backend/global_ecosystem/google_ecosystem/google_ecosystem.php';

function check(bool $condition, string $message): void
{
    if (!$condition) {
        throw new RuntimeException($message);
    }
}

check(is_file($managerPath), 'Google ecosystem PHP manager must exist.');
check(is_file($clientPath), 'Google ecosystem PHP client must exist.');
require_once $managerPath;
require_once $clientPath;

$manager = new GoogleEcosystemManager();
$status = $manager->status();
check(($status['success'] ?? false) === true, 'Manager status must report success.');
check(($status['provider'] ?? null) === 'Google', 'Manager provider identity must be Google.');
check(($status['ecosystem'] ?? null) === 'GOOGLE ECOSYSTEM', 'Manager ecosystem identity must be canonical.');
check(($status['root_path'] ?? null) === 'backend/global_ecosystem/google_ecosystem', 'Manager root path must be canonical.');
check(($status['catalog_index_file_present'] ?? false) === true, 'Google catalog index must exist.');
check(($status['official_inventory_file_present'] ?? false) === true, 'Google official inventory must exist.');
check(($status['live_google_api_discovery_fetched'] ?? true) === false, 'Offline manager must not claim live API discovery.');
check(($status['live_google_product_catalog_fetched'] ?? true) === false, 'Offline manager must not claim live product catalog access.');

$rejectedInsecureUrl = false;
try {
    new GoogleEcosystemClient('http://localhost', 'test-token');
} catch (RuntimeException $exception) {
    $rejectedInsecureUrl = str_contains($exception->getMessage(), 'HTTPS');
}
check($rejectedInsecureUrl, 'Google API client must reject non-HTTPS base URLs.');

$rejectedInvalidProductId = false;
try {
    $client = new GoogleEcosystemClient('https://example.test', 'test-token');
    $client->product('../invalid');
} catch (InvalidArgumentException $exception) {
    $rejectedInvalidProductId = true;
}
check($rejectedInvalidProductId, 'Google API client must reject path traversal in product IDs.');

echo "GOOGLE ECOSYSTEM PHP TESTS: PASS\\n";
