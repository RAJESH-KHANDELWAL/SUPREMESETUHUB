<?php
declare(strict_types=1);
/** Cross-layer index for Google Cloud; it does not provision resources. */
$scope = json_decode(file_get_contents(__DIR__ . '/catalog_scope.json') ?: '', true);
$inventory = json_decode(file_get_contents(__DIR__ . '/layer_inventory.json') ?: '', true);
$sources = json_decode(file_get_contents(__DIR__ . '/official_sources.json') ?: '', true);
if (!is_array($scope) || !is_array($inventory) || !is_array($sources)) {
    throw new RuntimeException('INVALID_GOOGLE_CLOUD_INDEX_METADATA');
}
$repoRoot = dirname(__DIR__, 4);
$paths = [];
foreach (($scope['layer_paths'] ?? []) as $name => $path) {
    $paths[$name] = ['path' => $path, 'exists' => is_dir($repoRoot . '/' . $path)];
}
$result = [
    'provider' => 'Google Cloud',
    'role' => 'CROSS_LAYER_INDEX',
    'status' => 'metadata_index_ready',
    'official_documentation_reference_entries' => $inventory['official_documentation_reference_snapshot']['entry_count'] ?? null,
    'official_documentation_categories' => $inventory['official_documentation_reference_snapshot']['category_count'] ?? null,
    'commercial_catalog_headline' => $inventory['commercial_catalog_headline']['text'] ?? null,
    'layers' => $paths,
    'all_layer_paths_present' => count($paths) > 0 && count(array_filter($paths, fn($v) => $v['exists'])) === count($paths),
    'official_source_count' => count($sources['sources'] ?? $sources),
    'live_connection_verified' => false,
    'resources_provisioned' => false
];
echo json_encode($result, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES) . PHP_EOL;
