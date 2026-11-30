<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleCloudTpuCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_tpu");
    }
}

function google_google_cloud_tpu_api_manager(): GoogleApiGoogleCloudTpuCoreEcosystemManager
{
    return new GoogleApiGoogleCloudTpuCoreEcosystemManager();
}
