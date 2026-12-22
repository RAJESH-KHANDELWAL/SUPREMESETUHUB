<?php
/** Cloudflare API metadata manager. No HTTP calls or credentials. */
function cloudflare_api_surface(): array {
    return json_decode((string) file_get_contents(__DIR__ . '/cloudflare_api_surface_inventory.json'), true, 512, JSON_THROW_ON_ERROR);
}
function cloudflare_api_list_resource_families(?string $scope = null): array {
    $rows = cloudflare_api_surface()['resource_families'];
    if ($scope === null) return $rows;
    return array_values(array_filter($rows, fn($row) => $row['scope'] === $scope));
}
function cloudflare_api_get_resource_family(string $id): ?array {
    foreach (cloudflare_api_surface()['resource_families'] as $row) if ($row['id'] === $id) return $row;
    return null;
}
