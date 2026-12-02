<?php
declare(strict_types=1);

$repositoryRoot = dirname(__DIR__, 4);
$ecosystems = [
    'API' => [
        'root' => $repositoryRoot . '/backend/api/global_ecosystem/global_api_ecosystem/global_entity_relationships_api_ecosystem',
        'inventory' => $repositoryRoot . '/backend/api/global_ecosystem/global_api_ecosystem/global_entity_relationships_api_ecosystem/category_inventory.json',
    ],
    'CORE' => [
        'root' => $repositoryRoot . '/backend/core/global_ecosystem/global_core_ecosystem/global_entity_relationships_core_ecosystem',
        'inventory' => $repositoryRoot . '/backend/core/global_ecosystem/global_core_ecosystem/global_entity_relationships_core_ecosystem/category_inventory.json',
    ],
];
$components = [
    'models' => ['Models', 'ModelsManager'],
    'schemas' => ['Schemas', 'SchemasManager'],
    'services' => ['Services', 'ServicesManager'],
    'events' => ['Events', 'EventsManager'],
];
$failures = [];
$checked = 0;

foreach ($ecosystems as $kind => $config) {
    $inventory = json_decode(
        (string) file_get_contents($config['inventory']),
        true,
        512,
        JSON_THROW_ON_ERROR
    );
    if (($inventory['category_count'] ?? null) !== 36 || count($inventory['categories'] ?? []) !== 36) {
        $failures[] = "{$kind}: expected exactly 36 inventory categories";
        continue;
    }

    foreach ($inventory['categories'] as $categoryRecord) {
        $category = $categoryRecord['directory'];
        foreach ($components as $component => [$namespacePart, $className]) {
            $managerPath = $config['root'] . '/' . $category . '/' . $component . '/manager.php';
            if (!is_file($managerPath)) {
                $failures[] = "Missing PHP manager: {$managerPath}";
                continue;
            }

            require_once $managerPath;
            $class = "GlobalEntityRelationships\\{$kind}\\{$category}\\{$namespacePart}\\{$className}";
            if (!class_exists($class)) {
                $failures[] = "Missing PHP class: {$class}";
                continue;
            }

            $status = $class::status();
            if (($status['success'] ?? false) !== true
                || ($status['ecosystem_type'] ?? null) !== $kind
                || ($status['category'] ?? null) !== $category
                || ($status['component'] ?? null) !== $component
                || ($status['persistence_enabled'] ?? true) !== false
                || ($status['live_integration_verified'] ?? true) !== false) {
                $failures[] = "Invalid PHP status contract: {$class}";
                continue;
            }
            $checked++;
        }
    }
}

if ($failures !== []) {
    fwrite(STDERR, implode(PHP_EOL, $failures) . PHP_EOL);
    exit(1);
}

echo "PHP CANONICAL PACKAGE TESTS: PASS ({$checked} managers across 72 categories)" . PHP_EOL;
