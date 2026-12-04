<?php
declare(strict_types=1);
/** Read-only manager for a Google Cloud documentation category. */
$raw = file_get_contents(__DIR__ . DIRECTORY_SEPARATOR . 'catalog.json');
if ($raw === false) { fwrite(STDERR, "Unable to read catalog.json\n"); exit(1); }
$data = json_decode($raw, true, 512, JSON_THROW_ON_ERROR);
$result = [
    'provider' => $data['provider'] ?? 'Google Cloud',
    'category_id' => $data['category_id'] ?? null,
    'category_name' => $data['category_name'] ?? null,
    'product_count' => count($data['products'] ?? []),
    'source_url' => $data['source_url'] ?? null,
    'live_connection_verified' => false,
    'provisioning_enabled' => false,
];
echo json_encode($result, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES) . PHP_EOL;
