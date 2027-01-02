<?php
declare(strict_types=1);

$root = dirname(__DIR__, 6);
$api = require $root . '/backend/api/global_ecosystem/global_api_ecosystem/adobe_api_ecosystem/manager.php';
$status = $api->status();
$families = array_column($status['families'], null, 'folder');
$records = json_decode(json_encode($families, JSON_THROW_ON_ERROR), true, 512, JSON_THROW_ON_ERROR);
if (count($records) !== $status['family_count'] || array_column($records, 'folder') !== array_keys($records)) {
    throw new RuntimeException('API family identity lost during JSON round trip');
}
echo "Adobe model checks passed.\n";
