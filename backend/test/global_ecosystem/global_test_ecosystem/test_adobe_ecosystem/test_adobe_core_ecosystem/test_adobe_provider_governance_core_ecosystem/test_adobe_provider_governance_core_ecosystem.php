<?php
declare(strict_types=1);

$root = dirname(__DIR__, 7);
$api = require $root . '/backend/api/global_ecosystem/global_api_ecosystem/adobe_api_ecosystem/manager.php';
$status = $api->status();
$families = array_column($status['families'], null, 'folder');
foreach ($families as $family) {
    if (empty($family['entitlement_requirements']['access_gate'])
        || $family['authentication_configured'] || $family['api_calls_performed'] !== 0) {
        throw new RuntimeException('Invalid provider access boundary');
    }
}
echo "Adobe provider_governance_core checks passed.\n";
