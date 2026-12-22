<?php
/** Executable PHP smoke test for GLOBAL ENTITY RELATIONSHIPS CORE ECOSYSTEM. */
declare(strict_types=1);

$root = dirname(__DIR__);
$inventoryPath = $root . '/category_inventory.json';
$inventory = json_decode((string) file_get_contents($inventoryPath), true);
$categories = $inventory['categories'] ?? [];
$expectedCount = $inventory['category_count'] ?? 0;

if ($expectedCount !== 38 || count($categories) !== $expectedCount) {
    fwrite(STDERR, 'CORE category inventory must contain exactly 38 packages.' . PHP_EOL);
    exit(1);
}

foreach ($categories as $category) {
    $directory = $category['directory'] ?? '';
    if ($directory === '' || !is_dir($root . '/' . $directory)) {
        fwrite(STDERR, 'Missing CORE category directory: ' . $directory . PHP_EOL);
        exit(1);
    }
}

require_once $root . '/manager.php';
$status = GlobalEntityRelationshipsCoreManager::status();
if (($status['live_connection_verified'] ?? null) !== false
    || ($status['persistence_enabled'] ?? null) !== false) {
    fwrite(STDERR, 'CORE manager must remain metadata-only.' . PHP_EOL);
    exit(1);
}
echo "CORE ecosystem PHP smoke test passed (38 inventory categories)." . PHP_EOL;
