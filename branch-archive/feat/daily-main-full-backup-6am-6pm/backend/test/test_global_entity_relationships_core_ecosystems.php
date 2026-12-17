<?php
declare(strict_types=1);

/** Backend-level CORE entity relationships ecosystem contract test. */

$repositoryRoot = dirname(__DIR__, 2);
$ecosystemRoot = $repositoryRoot . '/backend/core/global_ecosystem/global_core_ecosystem/global_entity_relationships_core_ecosystem';
$inventoryPath = $ecosystemRoot . '/category_inventory.json';
$requiredDirectories = ['model', 'schema', 'service', 'event', 'test'];
$requiredFiles = ['manager.py', 'manager.php', 'README.md', 'ecosystem_manifest.json'];
$failures = [];

if (!is_file($inventoryPath)) {
    $failures[] = 'Missing category_inventory.json';
} else {
    $inventory = json_decode((string) file_get_contents($inventoryPath), true);
    if (!is_array($inventory) || !isset($inventory['categories']) || !is_array($inventory['categories'])) {
        $failures[] = 'Invalid category inventory';
    } else {
        $categories = $inventory['categories'];
        if (($inventory['category_count'] ?? null) !== 36 || count($categories) !== 36) {
            $failures[] = 'Expected exactly 36 categories';
        }

        $seen = [];
        foreach ($categories as $category) {
            $directory = $category['directory'] ?? '';
            if ($directory === '' || in_array($directory, $seen, true)) {
                $failures[] = 'Missing or duplicate category directory entry';
                continue;
            }
            $seen[] = $directory;
            $package = $ecosystemRoot . '/' . $directory;

            if (!is_dir($package)) {
                $failures[] = "$directory: package directory missing";
                continue;
            }
            foreach ($requiredDirectories as $requiredDirectory) {
                if (!is_dir($package . '/' . $requiredDirectory)) {
                    $failures[] = "$directory: missing $requiredDirectory/";
                }
            }
            foreach ($requiredFiles as $requiredFile) {
                if (!is_file($package . '/' . $requiredFile)) {
                    $failures[] = "$directory: missing $requiredFile";
                }
            }
            foreach (['model', 'schema', 'service', 'event'] as $moduleDirectory) {
                if (!is_file($package . '/' . $moduleDirectory . '/__init__.py')) {
                    $failures[] = "$directory: missing $moduleDirectory/__init__.py";
                }
            }
            if ((glob($package . '/test/test_*.py') ?: []) === []) {
                $failures[] = "$directory: no package Python tests";
            }
        }
    }
}

if ($failures !== []) {
    fwrite(STDERR, implode(PHP_EOL, $failures) . PHP_EOL);
    exit(1);
}

echo 'CORE Entity Relationships backend test: PASS (36 categories)' . PHP_EOL;
