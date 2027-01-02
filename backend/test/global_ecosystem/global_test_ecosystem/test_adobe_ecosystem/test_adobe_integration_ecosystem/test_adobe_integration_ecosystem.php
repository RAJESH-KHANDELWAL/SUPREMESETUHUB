<?php
declare(strict_types=1);

$root = dirname(__DIR__, 6);
$api = require $root . '/backend/api/global_ecosystem/global_api_ecosystem/adobe_api_ecosystem/manager.php';
$status = $api->status();
$families = array_column($status['families'], null, 'folder');
foreach ($families as $id => $family) {
    if ($id !== $family['entitlement_requirements']['id'] || $family['provider'] !== 'adobe') {
        throw new RuntimeException("Invalid Adobe integration mapping for $id");
    }
}
echo "Adobe integration checks passed.\n";
