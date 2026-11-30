<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleCloudStorageManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_storage");
    }
}

function google_google_cloud_storage_api_manager(): GoogleApiGoogleCloudStorageManager
{
    return new GoogleApiGoogleCloudStorageManager();
}
