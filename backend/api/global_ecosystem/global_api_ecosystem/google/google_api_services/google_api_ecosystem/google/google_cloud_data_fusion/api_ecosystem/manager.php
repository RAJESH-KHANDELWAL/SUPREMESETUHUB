<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleCloudDataFusionCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_data_fusion");
    }
}

function google_google_cloud_data_fusion_api_manager(): GoogleApiGoogleCloudDataFusionCoreEcosystemManager
{
    return new GoogleApiGoogleCloudDataFusionCoreEcosystemManager();
}
