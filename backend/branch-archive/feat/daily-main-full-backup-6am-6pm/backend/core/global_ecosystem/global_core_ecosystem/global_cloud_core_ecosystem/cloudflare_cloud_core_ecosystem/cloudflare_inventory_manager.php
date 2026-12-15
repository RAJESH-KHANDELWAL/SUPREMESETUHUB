<?php
/** Cloudflare CORE inventory manager. Offline metadata only. */
function cloudflare_core_inventory(): array {
    $path = __DIR__ . '/cloudflare_product_inventory.json';
    $data = json_decode((string) file_get_contents($path), true, 512, JSON_THROW_ON_ERROR);
    return $data;
}
function cloudflare_core_list_products(?string $domain = null): array {
    $rows = cloudflare_core_inventory()['products'];
    if ($domain === null) return $rows;
    return array_values(array_filter($rows, fn($row) => $row['domain'] === $domain));
}
function cloudflare_core_get_product(string $id): ?array {
    foreach (cloudflare_core_inventory()['products'] as $row) if ($row['id'] === $id) return $row;
    return null;
}
