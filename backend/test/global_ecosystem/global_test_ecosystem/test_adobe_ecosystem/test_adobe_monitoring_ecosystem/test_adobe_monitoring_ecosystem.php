<?php
declare(strict_types=1);

$root = dirname(__DIR__, 6);
$api = require $root . '/backend/api/global_ecosystem/global_api_ecosystem/adobe_api_ecosystem/manager.php';
$status = $api->status();
$families = array_column($status['families'], null, 'folder');
if ($status['endpoint_catalog_entries_total'] !== array_sum(array_column($families, 'endpoint_catalog_count'))
    || $status['live_api_connections_verified'] !== 0 || $status['api_calls_performed'] !== 0) {
    throw new RuntimeException('Adobe monitoring totals are inconsistent');
}
echo "Adobe monitoring checks passed.\n";
