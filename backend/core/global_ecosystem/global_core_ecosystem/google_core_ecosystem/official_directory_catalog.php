<?php
declare(strict_types=1);

// Share the same directory snapshot as the Python catalogue.
return (static function (): array {
    $source = dirname(__DIR__, 4) . '/global_ecosystem/google_ecosystem/google_official_data/google_products_folder_index.json';
    $directory = json_decode(file_get_contents($source), true, 512, JSON_THROW_ON_ERROR);
    $products = array_values(array_unique(array_column($directory['products'], 'display_name')));
    return [
        'source_url' => $directory['source_url'],
        'source_filters' => ['For all', 'For business', 'For developers'],
        'products' => $products,
        'count' => count($products),
        'api_status' => 'NOT_ASSESSED',
    ];
})();
