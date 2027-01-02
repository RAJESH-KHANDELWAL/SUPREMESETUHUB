<?php
declare(strict_types=1);

$api = dirname(__DIR__, 6) . '/backend/api/global_ecosystem/global_api_ecosystem/adobe_api_ecosystem';
$manager = require $api . '/manager.php';
$status = $manager->status();
if ($status['provider'] !== 'Adobe'
    || $status['data_policy'] !== 'ADOBE_OFFICIAL_PUBLIC_DOCUMENTATION_ONLY'
    || $status['family_count'] !== 10
    || $status['entitlement_requirements_documented'] !== $status['family_count']
    || $status['account_entitlements_verified'] !== 0
    || $status['live_api_connections_verified'] !== 0
    || $status['api_calls_performed'] !== 0
    || $status['authentication_configured'] !== false) {
    throw new RuntimeException('Adobe provider configuration or entitlement boundary failed.');
}
foreach ($status['families'] as $family) {
    if ($family['provider'] !== 'adobe' || $family['folder'] !== $family['entitlement_requirements']['id']
        || $family['authentication_configured'] !== false || $family['api_calls_performed'] !== 0) {
        throw new RuntimeException('Provider family or entitlement mismatch.');
    }
}
echo "Adobe provider governance checks passed.\n";
