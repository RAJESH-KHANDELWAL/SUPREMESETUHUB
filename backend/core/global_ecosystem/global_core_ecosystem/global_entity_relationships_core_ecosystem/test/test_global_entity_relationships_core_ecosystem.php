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

foreach ([
    'CORE' => $root . '/architecture',
    'API' => dirname(__DIR__, 5) . '/api/global_ecosystem/global_api_ecosystem/global_entity_relationships_api_ecosystem/architecture',
] as $ecosystem => $architectureRoot) {
    $manifestPath = $architectureRoot . '/architecture_manifest.json';
    $manifest = json_decode(
        (string) file_get_contents($manifestPath),
        true,
        512,
        JSON_THROW_ON_ERROR
    );
    foreach (($manifest['layers'] ?? []) as $layer) {
        $id = $layer['id'];
        $layerDirectory = $architectureRoot . '/layers/' . $id;
        $managerPath = $layerDirectory . '/manager.php';
        if (!is_file($managerPath)) {
            fwrite(STDERR, "Missing PHP architecture layer manager: {$managerPath}" . PHP_EOL);
            exit(1);
        }
        require_once $managerPath;
        $parts = array_map(
            static fn (string $part): string => str_replace(' ', '', ucwords(str_replace('_', ' ', $part))),
            explode('_', $id)
        );
        $class = '\\\\GlobalEntityRelationships\\\\' . $ecosystem . '\\\\Architecture\\\\Layers\\\\' . implode('\\\\', $parts) . '\\\\Manager';
        if (!class_exists($class)) {
            fwrite(STDERR, "Missing PHP architecture manager class: {$class}" . PHP_EOL);
            exit(1);
        }
        $layerStatus = $class::status();
        if (($layerStatus['success'] ?? false) !== true || ($layerStatus['layer_id'] ?? null) !== $id) {
            fwrite(STDERR, "Invalid PHP architecture layer status: {$id}" . PHP_EOL);
            exit(1);
        }
    }

    $rootManagerPath = $architectureRoot . '/manager.php';
    require_once $rootManagerPath;
    $rootClass = '\\\\GlobalEntityRelationships\\\\' . $ecosystem . '\\\\Architecture\\\\Manager';
    if (!class_exists($rootClass)) {
        fwrite(STDERR, "Missing PHP architecture root manager: {$rootClass}" . PHP_EOL);
        exit(1);
    }
    $architectureStatus = $rootClass::status();
    if (($architectureStatus['success'] ?? false) !== true
        || ($architectureStatus['architecture_layer_count'] ?? null) !== count($manifest['layers'] ?? [])) {
        fwrite(STDERR, "Invalid PHP architecture root status for {$ecosystem}" . PHP_EOL);
        exit(1);
    }
}

echo 'CORE ecosystem PHP smoke test passed (' . $expectedCount . ' inventory categories).' . PHP_EOL;
