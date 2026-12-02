<?php
/** Executable PHP smoke test for GLOBAL ENTITY RELATIONSHIPS CORE ECOSYSTEM. */
declare(strict_types=1);

$root = dirname(__DIR__);
$inventoryPath = $root . '/category_inventory.json';
if (!is_file($inventoryPath)) {
    fwrite(STDERR, 'Missing CORE category inventory.' . PHP_EOL);
    exit(1);
}
$inventory = json_decode(
    (string) file_get_contents($inventoryPath),
    true,
    512,
    JSON_THROW_ON_ERROR
);
$categoryRecords = $inventory['categories'] ?? null;
$expectedCount = $inventory['category_count'] ?? null;
if (!is_array($categoryRecords) || !is_int($expectedCount) || count($categoryRecords) !== $expectedCount) {
    fwrite(STDERR, 'CORE category inventory is malformed or inconsistent.' . PHP_EOL);
    exit(1);
}

foreach ($categoryRecords as $record) {
    $directory = $record['directory'] ?? null;
    if (!is_string($directory) || $directory === '' || basename($directory) !== $directory) {
        fwrite(STDERR, 'Invalid category directory entry.' . PHP_EOL);
        exit(1);
    }
    $categoryPath = $root . '/' . $directory;
    foreach (['manager.py', 'manager.php', '__init__.py', 'README.md'] as $filename) {
        if (!is_file($categoryPath . '/' . $filename)) {
            fwrite(STDERR, 'Missing ' . $filename . ' in ' . $directory . PHP_EOL);
            exit(1);
        }
    }
}

require_once $root . '/manager.php';
$status = GlobalEntityRelationshipsCoreManager::status();
if (($status['live_connection_verified'] ?? null) !== false
    || ($status['persistence_enabled'] ?? null) !== false) {
    fwrite(STDERR, 'CORE manager must remain metadata-only.' . PHP_EOL);
    exit(1);
}
echo 'CORE ecosystem PHP smoke test passed (' . $expectedCount . ' inventory categories).' . PHP_EOL;
