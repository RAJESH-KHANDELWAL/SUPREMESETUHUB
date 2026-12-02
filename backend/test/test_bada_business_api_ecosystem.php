<?php
declare(strict_types=1);

/** Executable PHP contract tests for the Bada Business API ecosystem. */
require_once __DIR__ . '/../api/global_ecosystem/global_api_ecosystem/bada_business_api_ecosystem/manager.php';
require_once __DIR__ . '/../api/global_ecosystem/global_api_ecosystem/bada_business_api_ecosystem/links/manager.php';

function assertApiCondition(bool $condition, string $message): void
{
    if (!$condition) {
        fwrite(STDERR, "FAIL: {$message}\n");
        exit(1);
    }
}

$api = BadaBusinessProductAPIManager::getApi();
$apiStatus = BadaBusinessProductAPIManager::status();
$linkApi = BadaBusinessLinksAPIManager::getApi();
$linkStatus = BadaBusinessLinksAPIManager::status();

assertApiCondition($api['provider'] === 'bada_business', 'API provider ID');
assertApiCondition($api['api_status'] === 'NOT_VERIFIED', 'Do not claim an unverified public API');
assertApiCondition($api['official_documentation_url'] === null, 'No invented official API documentation');
assertApiCondition($api['live_connection_verified'] === false, 'API must not claim a live connection');
assertApiCondition(BadaBusinessProductAPIManager::isImplementable() === false, 'Unverified API must not be implementable');
assertApiCondition($apiStatus['success'] === true, 'API product status');
assertApiCondition($apiStatus['api_calls_performed'] === 0, 'No remote API calls are performed');
assertApiCondition($linkApi['api_status'] === 'NOT_VERIFIED', 'Links API facade remains unverified');
assertApiCondition($linkStatus['success'] === true, 'Links API status');
assertApiCondition($linkStatus['api_calls_performed'] === 0, 'Links API facade performs no remote calls');

echo "Bada Business API PHP tests passed.\n";
