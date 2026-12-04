<?php
declare(strict_types=1);
/** Read-only Google Cloud product catalogue manager; never provisions resources. */
$catalogPath = __DIR__ . DIRECTORY_SEPARATOR . 'catalog_scope.json';
$raw = file_get_contents($catalogPath);
if ($raw === false) { fwrite(STDERR, "Unable to read catalog_scope.json\n"); exit(1); }
$data = json_decode($raw, true, 512, JSON_THROW_ON_ERROR);
$result = [
    'provider' => $data['provider'] ?? 'Google Cloud',
    'product' => $data['product']['name'] ?? null,
    'category' => $data['category']['name'] ?? null,
    'evidence_status' => $data['evidence']['status'] ?? null,
    'implementation_status' => $data['implementation_status'] ?? 'CATALOG_ONLY',
    'technical_mapping_status' => $data['technical_mapping_status'] ?? 'NOT_YET_MAPPED',
    'live_connection_verified' => false,
    'provisioning_enabled' => false,
];
echo json_encode($result, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES) . PHP_EOL;
