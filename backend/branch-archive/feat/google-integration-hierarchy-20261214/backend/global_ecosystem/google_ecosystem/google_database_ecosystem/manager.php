<?php
/** Evidence-aware read-only manager for Google DATABASE. */
function google_read_json(string $name): array {
    $raw = file_get_contents(__DIR__ . '/' . $name);
    $data = json_decode($raw === false ? '' : $raw, true);
    if (!is_array($data)) { throw new RuntimeException('INVALID_JSON: ' . $name); }
    return $data;
}
$scope = google_read_json('catalog_scope.json');
$inventory = google_read_json('layer_inventory.json');
$sources = google_read_json('official_sources.json');
if (($scope['layer'] ?? null) !== 'DATABASE') { throw new RuntimeException('LAYER_SCOPE_MISMATCH'); }
$rows = $sources['sources'] ?? $sources;
if (!is_array($rows)) { throw new RuntimeException('OFFICIAL_SOURCES_MUST_BE_A_LIST'); }
$required = ['README.md','catalog_scope.json','layer_inventory.json','official_sources.json','manager.py','manager.php','test.py','test_manager.py'];
$files = [];
foreach ($required as $name) { $files[$name] = is_file(__DIR__ . '/' . $name); }
$result = [
    'ecosystem' => 'Google',
    'layer' => 'DATABASE',
    'status' => 'metadata_index_ready',
    'classification' => $inventory['classification'] ?? 'repository_defined_technical_view',
    'official_google_taxonomy' => $inventory['official_google_taxonomy'] ?? false,
    'repository_directory_count' => $inventory['direct_child_directory_count_in_canonical_package'] ?? $inventory['repository_package_count'] ?? null,
    'official_source_count' => count($rows),
    'official_source_ids' => array_values(array_map(static fn($row) => $row['id'] ?? $row['source_id'] ?? null, array_filter($rows, 'is_array'))),
    'required_files' => $files,
    'live_google_connection_verified' => false,
    'private_google_internal_details_claimed' => false
];
echo json_encode($result, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES) . PHP_EOL;
