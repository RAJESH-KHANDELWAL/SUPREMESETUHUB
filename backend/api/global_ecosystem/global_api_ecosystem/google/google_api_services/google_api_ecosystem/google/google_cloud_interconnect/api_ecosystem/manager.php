<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleCloudInterconnectCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_interconnect");
    }
}

function google_google_cloud_interconnect_api_manager(): GoogleApiGoogleCloudInterconnectCoreEcosystemManager
{
    return new GoogleApiGoogleCloudInterconnectCoreEcosystemManager();
}
