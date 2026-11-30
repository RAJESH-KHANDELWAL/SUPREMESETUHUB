<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleCloudHubCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_hub");
    }
}

function google_google_cloud_hub_core_manager(): GoogleCoreGoogleCloudHubCoreEcosystemManager
{
    return new GoogleCoreGoogleCloudHubCoreEcosystemManager();
}
