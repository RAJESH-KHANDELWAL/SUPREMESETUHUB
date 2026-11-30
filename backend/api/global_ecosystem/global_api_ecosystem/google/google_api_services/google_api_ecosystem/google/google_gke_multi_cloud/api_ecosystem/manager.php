<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleGkeMultiCloudCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_gke_multi_cloud");
    }
}

function google_google_gke_multi_cloud_api_manager(): GoogleApiGoogleGkeMultiCloudCoreEcosystemManager
{
    return new GoogleApiGoogleGkeMultiCloudCoreEcosystemManager();
}
