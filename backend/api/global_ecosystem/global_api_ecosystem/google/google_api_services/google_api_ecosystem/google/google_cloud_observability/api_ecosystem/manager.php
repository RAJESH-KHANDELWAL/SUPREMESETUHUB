<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleCloudObservabilityCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_observability");
    }
}

function google_google_cloud_observability_api_manager(): GoogleApiGoogleCloudObservabilityCoreEcosystemManager
{
    return new GoogleApiGoogleCloudObservabilityCoreEcosystemManager();
}
