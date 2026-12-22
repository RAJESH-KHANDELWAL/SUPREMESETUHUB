<?php
/** Read-only metadata manager for the Google Workspace Core package. */
declare(strict_types=1);

function google_workspace_core_read_json(string $filename): array {
    $raw = file_get_contents(__DIR__ . '/' . $filename);
    if ($raw === false) {
        throw new RuntimeException('Unable to read Google Workspace metadata: ' . $filename);
    }
    $data = json_decode($raw, true, 512, JSON_THROW_ON_ERROR);
    if (!is_array($data)) {
        throw new RuntimeException('Workspace metadata must decode to an array: ' . $filename);
    }
    return $data;
}

function google_workspace_core_manifest(): array {
    return google_workspace_core_read_json('product_manifest.json');
}

function google_workspace_core_metadata_files(): array {
    return [
        'official_inventory' => 'official_inventory.json',
        'capability_matrix' => 'capability_matrix.json',
        'api_registry' => 'api_registry.json',
        'security_and_authorization' => 'security_and_authorization.json',
        'product_relationships' => 'product_relationships.json',
    ];
}

function google_workspace_core_get_metadata(string $name): array {
    $files = google_workspace_core_metadata_files();
    if (!isset($files[$name])) {
        throw new InvalidArgumentException('Unknown Workspace metadata document: ' . $name);
    }
    return google_workspace_core_read_json($files[$name]);
}

function google_workspace_core_get_full_catalog(): array {
    $catalog = [];
    foreach (google_workspace_core_metadata_files() as $name => $_filename) {
        $catalog[$name] = google_workspace_core_get_metadata($name);
    }
    return $catalog;
}

function google_workspace_core_status(): array {
    $manifest = google_workspace_core_manifest();
    $inventory = google_workspace_core_get_metadata('official_inventory');
    $apis = google_workspace_core_get_metadata('api_registry');
    $capabilities = google_workspace_core_get_metadata('capability_matrix');
    return [
        'success' => true,
        'provider' => $manifest['provider'],
        'product_id' => $manifest['product_id'],
        'product_name' => $manifest['product_name'],
        'mapping_status' => $manifest['mapping_status'],
        'suite_component_count' => count($inventory['suite_components']),
        'documented_api_surface_count' => count($apis['api_surfaces']),
        'mcp_server_count' => count($apis['mcp_servers']),
        'capability_domain_count' => count($capabilities['domains']),
        'metadata_documents' => array_keys(google_workspace_core_metadata_files()),
        'live_connection_verified' => false,
        'manager_mode' => 'READ_ONLY_METADATA',
    ];
}

if (PHP_SAPI === 'cli' && basename(__FILE__) === basename($_SERVER['SCRIPT_FILENAME'] ?? '')) {
    echo json_encode(google_workspace_core_status(), JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES) . PHP_EOL;
}
