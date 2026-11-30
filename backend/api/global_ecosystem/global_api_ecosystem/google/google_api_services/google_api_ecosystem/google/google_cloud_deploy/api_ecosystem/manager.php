<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleCloudDeployCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_deploy");
    }
}

function google_google_cloud_deploy_api_manager(): GoogleApiGoogleCloudDeployCoreEcosystemManager
{
    return new GoogleApiGoogleCloudDeployCoreEcosystemManager();
}
