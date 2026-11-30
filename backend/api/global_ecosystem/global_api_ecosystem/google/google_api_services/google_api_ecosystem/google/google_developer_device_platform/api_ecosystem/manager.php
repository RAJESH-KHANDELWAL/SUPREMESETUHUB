<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleDeveloperDevicePlatformCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_developer_device_platform");
    }
}

function google_google_developer_device_platform_api_manager(): GoogleApiGoogleDeveloperDevicePlatformCoreEcosystemManager
{
    return new GoogleApiGoogleDeveloperDevicePlatformCoreEcosystemManager();
}
