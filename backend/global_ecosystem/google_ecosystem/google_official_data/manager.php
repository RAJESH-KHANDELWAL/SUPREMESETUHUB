<?php
/** Read-only index for four source-scoped Google official catalogues. */
$files = [
    'google_products_directory' => 'google_products_directory.json',
    'google_cloud_commercial_catalog' => 'google_cloud_commercial_catalog.json',
    'google_cloud_documentation_product_list' => 'google_cloud_documentation_product_list.json',
    'google_api_discovery_directory' => 'google_api_discovery_directory.json'
];
$catalogs = [];
foreach ($files as $id => $filename) {
    $raw = file_get_contents(__DIR__ . '/' . $filename);
    $data = json_decode($raw === false ? '' : $raw, true);
    if (!is_array($data)) { throw new RuntimeException('INVALID_CATALOG: ' . $filename); }
    $catalogs[$id] = $data;
}
$products = $catalogs['google_products_directory']['deduplicated'] ?? [];
$cloud = $catalogs['google_cloud_commercial_catalog'];
$docs = $catalogs['google_cloud_documentation_product_list'];
$api = $catalogs['google_api_discovery_directory'];
$result = [
    'provider' => 'Google',
    'catalogue_count' => count($catalogs),
    'source_scoped_counts' => [
        'google_products_directory' => $products['count'] ?? null,
        'google_cloud_commercial_visible_partial_entries' => count($cloud['items'] ?? []),
        'google_cloud_official_headline' => $cloud['official_headline'] ?? null,
        'google_cloud_documentation_entries' => $docs['product_count'] ?? null,
        'google_api_discovery_entries' => $api['count'] ?? null
    ],
    'single_google_wide_total' => null,
    'live_fetch_performed' => false,
    'counting_policy' => 'Do not sum overlapping catalogues or API-version records.'
];
echo json_encode($result, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES) . PHP_EOL;
