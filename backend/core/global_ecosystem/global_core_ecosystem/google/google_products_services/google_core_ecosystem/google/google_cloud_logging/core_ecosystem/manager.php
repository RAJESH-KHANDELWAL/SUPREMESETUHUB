<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleCloudLoggingManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_logging");
    }
}

function google_google_cloud_logging_core_manager(): GoogleCoreGoogleCloudLoggingManager
{
    return new GoogleCoreGoogleCloudLoggingManager();
}
