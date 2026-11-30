<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleCloudNgfwCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_ngfw");
    }
}

function google_google_cloud_ngfw_api_manager(): GoogleApiGoogleCloudNgfwCoreEcosystemManager
{
    return new GoogleApiGoogleCloudNgfwCoreEcosystemManager();
}
