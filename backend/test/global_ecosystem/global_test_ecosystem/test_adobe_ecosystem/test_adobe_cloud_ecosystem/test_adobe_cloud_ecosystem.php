<?php
declare(strict_types=1);

$root = dirname(__DIR__, 6);
$api = require $root . '/backend/api/global_ecosystem/global_api_ecosystem/adobe_api_ecosystem/manager.php';
$status = $api->status();
$families = array_column($status['families'], null, 'folder');
$assets = $families['adobe_creative_cloud_assets_api_ecosystem'];
if (!$assets['entitlement_requirements']['access_gate']
    || $assets['endpoint_catalog_count'] !== count($assets['endpoint_catalog'])) {
    throw new RuntimeException('Creative Cloud contract mismatch');
}
echo "Adobe cloud checks passed.\n";
