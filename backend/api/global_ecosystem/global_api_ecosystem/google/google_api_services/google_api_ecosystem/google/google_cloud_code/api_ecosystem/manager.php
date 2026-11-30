<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleCloudCodeCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_code");
    }
}

function google_google_cloud_code_api_manager(): GoogleApiGoogleCloudCodeCoreEcosystemManager
{
    return new GoogleApiGoogleCloudCodeCoreEcosystemManager();
}
