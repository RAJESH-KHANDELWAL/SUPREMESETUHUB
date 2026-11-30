<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleCloudKmsManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_kms");
    }
}

function google_google_cloud_kms_api_manager(): GoogleApiGoogleCloudKmsManager
{
    return new GoogleApiGoogleCloudKmsManager();
}
