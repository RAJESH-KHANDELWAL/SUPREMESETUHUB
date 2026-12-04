<?php
/** Read-only metadata manager for the Google Workspace Core package. */
declare(strict_types=1);

function google_workspace_core_manifest(): array {
    $path = __DIR__ . '/product_manifest.json';
    $raw = file_get_contents($path);
    if ($raw === false) {
        throw new RuntimeException('Unable to read Google Workspace product manifest.');
    }
    $data = json_decode($raw, true, 512, JSON_THROW_ON_ERROR);
    return $data;
}

function google_workspace_core_status(): array {
    $manifest = google_workspace_core_manifest();
    return [
        'success' => true,
        'provider' => $manifest['provider'],
        'product_id' => $manifest['product_id'],
        'product_name' => $manifest['product_name'],
        'mapping_status' => $manifest['mapping_status'],
        'live_connection_verified' => $manifest['live_connection_verified'],
        'manager_mode' => 'READ_ONLY_METADATA',
    ];
}

if (PHP_SAPI === 'cli' && basename(__FILE__) === basename($_SERVER['SCRIPT_FILENAME'] ?? '')) {
    echo json_encode(google_workspace_core_status(), JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES) . PHP_EOL;
}
