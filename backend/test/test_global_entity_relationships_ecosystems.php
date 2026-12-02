<?php
declare(strict_types=1);

/**
 * Repository-level contract tests for Entity Relationships CORE and API.
 */

$repositoryRoot = dirname(__DIR__, 2);
$ecosystems = [
    'CORE' => $repositoryRoot . '/backend/core/global_ecosystem/global_core_ecosystem/global_entity_relationships_core_ecosystem',
    'API' => $repositoryRoot . '/backend/api/global_ecosystem/global_api_ecosystem/global_entity_relationships_api_ecosystem',
];
$requiredDirectories = ['model', 'schema', 'service', 'event', 'test'];
$requiredFiles = ['manager.py', 'manager.php', 'README.md', 'ecosystem_manifest.json'];
$failures = [];

foreach ($ecosystems as $name => $root) {
    $inventoryPath = $root . '/category_inventory.json';
    if (!is_file($inventoryPath)) {
        $failures[] = "$name: missing category_inventory.json";
        continue;
    }

    $inventory = json_decode((string) file_get_contents($inventoryPath), true);
    if (!is_array($inventory) || !isset($inventory['categories']) || !is_array($inventory['categories'])) {
        $failures[] = "$name: invalid category inventory";
        continue;
    }

    $categories = $inventory['categories'];
    if (($inventory['category_count'] ?? null) !== 36 || count($categories) !== 36) {
        $failures[] = "$name: expected exactly 36 categories";
    }

    $seen = [];
    foreach ($categories as $category) {
        $directory = $category['directory'] ?? '';
        if ($directory === '' || in_array($directory, $seen, true)) {
            $failures[] = "$name: missing or duplicate category directory entry";
            continue;
        }
        $seen[] = $directory;
        $package = $root . '/' . $directory;

        if (!is_dir($package)) {
            $failures[] = "$name/$directory: package directory missing";
            continue;
        }

        foreach ($requiredDirectories as $requiredDirectory) {
            if (!is_dir($package . '/' . $requiredDirectory)) {
                $failures[] = "$name/$directory: missing $requiredDirectory/";
            }
        }
        foreach ($requiredFiles as $requiredFile) {
            if (!is_file($package . '/' . $requiredFile)) {
                $failures[] = "$name/$directory: missing $requiredFile";
            }
        }
        foreach (['model', 'schema', 'service', 'event'] as $moduleDirectory) {
            if (!is_file($package . '/' . $moduleDirectory . '/__init__.py')) {
                $failures[] = "$name/$directory: missing $moduleDirectory/__init__.py";
            }
        }
        $packageTests = glob($package . '/test/test_*.py') ?: [];
        if ($packageTests === []) {
            $failures[] = "$name/$directory: no package Python tests";
        }
    }
}

if ($failures !== []) {
    fwrite(STDERR, implode(PHP_EOL, $failures) . PHP_EOL);
    exit(1);
}

echo "Entity Relationships CORE/API backend test: PASS (36 categories each)" . PHP_EOL;
