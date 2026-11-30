<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleCloudIdsCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_ids");
    }
}

function google_google_cloud_ids_api_manager(): GoogleApiGoogleCloudIdsCoreEcosystemManager
{
    return new GoogleApiGoogleCloudIdsCoreEcosystemManager();
}
