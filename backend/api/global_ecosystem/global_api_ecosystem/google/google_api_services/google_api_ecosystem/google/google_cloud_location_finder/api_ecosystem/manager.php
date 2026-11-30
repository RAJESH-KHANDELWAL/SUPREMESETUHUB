<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleCloudLocationFinderCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_location_finder");
    }
}

function google_google_cloud_location_finder_api_manager(): GoogleApiGoogleCloudLocationFinderCoreEcosystemManager
{
    return new GoogleApiGoogleCloudLocationFinderCoreEcosystemManager();
}
