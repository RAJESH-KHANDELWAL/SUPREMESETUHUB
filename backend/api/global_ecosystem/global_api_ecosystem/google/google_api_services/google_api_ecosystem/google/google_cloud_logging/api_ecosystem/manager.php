<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleCloudLoggingManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_logging");
    }
}

function google_google_cloud_logging_api_manager(): GoogleApiGoogleCloudLoggingManager
{
    return new GoogleApiGoogleCloudLoggingManager();
}
