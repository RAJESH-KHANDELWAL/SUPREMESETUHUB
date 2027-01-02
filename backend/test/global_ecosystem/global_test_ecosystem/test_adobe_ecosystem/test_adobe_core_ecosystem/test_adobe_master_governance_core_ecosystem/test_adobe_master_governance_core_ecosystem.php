<?php
declare(strict_types=1);

$root = dirname(__DIR__, 7);
$api = require $root . '/backend/api/global_ecosystem/global_api_ecosystem/adobe_api_ecosystem/manager.php';
$status = $api->status();
$families = array_column($status['families'], null, 'folder');
if ($status['family_count'] !== 10 || $status['entitlement_requirements_documented'] !== count($families)
    || $status['data_policy'] !== 'ADOBE_OFFICIAL_PUBLIC_DOCUMENTATION_ONLY') {
    throw new RuntimeException('Incomplete Adobe governance coverage');
}
echo "Adobe master_governance_core checks passed.\n";
