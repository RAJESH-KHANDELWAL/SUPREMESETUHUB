<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleCloudHubCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_hub");
    }
}

function google_google_cloud_hub_api_manager(): GoogleApiGoogleCloudHubCoreEcosystemManager
{
    return new GoogleApiGoogleCloudHubCoreEcosystemManager();
}
