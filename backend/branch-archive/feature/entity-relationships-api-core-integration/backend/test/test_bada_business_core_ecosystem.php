<?php
declare(strict_types=1);

/** Executable PHP contract tests for the Bada Business CORE ecosystem. */
require_once __DIR__ . '/../core/global_ecosystem/global_core_ecosystem/bada_business_core_ecosystem/manager.php';
require_once __DIR__ . '/../core/global_ecosystem/global_core_ecosystem/bada_business_core_ecosystem/links/manager.php';

function assertCoreCondition(bool $condition, string $message): void
{
    if (!$condition) {
        fwrite(STDERR, "FAIL: {$message}\n");
        exit(1);
    }
}

$product = BadaBusinessProductCoreManager::getProduct();
$productStatus = BadaBusinessProductCoreManager::status();
$capabilities = BadaBusinessProductCoreManager::capabilities();
$linkModule = BadaBusinessLinksCoreManager::getModule();
$linkStatus = BadaBusinessLinksCoreManager::status();

assertCoreCondition($product['provider'] === 'bada_business', 'CORE provider ID');
assertCoreCondition($product['core_folder'] === 'bada_business_core_ecosystem', 'CORE package path');
assertCoreCondition($product['live_connection_verified'] === false, 'CORE must not claim a live connection');
assertCoreCondition($productStatus['success'] === true, 'CORE product status');
assertCoreCondition(in_array('read_product_metadata', $capabilities['declared'], true), 'CORE declared metadata capability');
assertCoreCondition($linkModule['mode'] === 'READ_ONLY', 'CORE links module must be read-only');
assertCoreCondition($linkStatus['success'] === true, 'CORE links module status');

echo "Bada Business CORE PHP tests passed.\n";
