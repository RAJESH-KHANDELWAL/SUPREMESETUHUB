<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleDeveloperDevicePlatformCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_developer_device_platform");
    }
}

function google_google_developer_device_platform_core_manager(): GoogleCoreGoogleDeveloperDevicePlatformCoreEcosystemManager
{
    return new GoogleCoreGoogleDeveloperDevicePlatformCoreEcosystemManager();
}
