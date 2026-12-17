<?php
/** Read-only manager for the canonical Google DATABASE package. */
$namespaces = [];
foreach (new DirectoryIterator(__DIR__) as $entry) {
    if ($entry->isDot() || !$entry->isDir()) { continue; }
    $name = $entry->getFilename();
    if (str_starts_with($name, 'google_') && str_ends_with($name, '_database_ecosystem')) {
        $namespaces[] = $name;
    }
}
sort($namespaces);
$result = [
    'provider' => 'Google',
    'layer' => 'DATABASE',
    'canonical_package' => __DIR__,
    'product_namespace_directory_count' => count($namespaces),
    'sample_namespaces' => array_slice($namespaces, 0, 10),
    'official_data_directory_present' => is_dir(__DIR__ . '/google_official_data'),
    'manager_pair_present' => is_file(__DIR__ . '/manager.py') && is_file(__DIR__ . '/manager.php'),
    'live_connection_verified' => false,
    'private_google_internal_details_claimed' => false
];
echo json_encode($result, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES) . PHP_EOL;
