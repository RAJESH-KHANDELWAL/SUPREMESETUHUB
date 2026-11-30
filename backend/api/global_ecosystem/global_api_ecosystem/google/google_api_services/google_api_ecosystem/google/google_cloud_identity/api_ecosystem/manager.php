<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleCloudIdentityManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_identity");
    }
}

function google_google_cloud_identity_api_manager(): GoogleApiGoogleCloudIdentityManager
{
    return new GoogleApiGoogleCloudIdentityManager();
}
