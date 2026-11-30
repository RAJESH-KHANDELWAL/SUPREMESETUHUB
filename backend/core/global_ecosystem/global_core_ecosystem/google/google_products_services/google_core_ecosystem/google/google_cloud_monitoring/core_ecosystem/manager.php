<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleCloudMonitoringManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_monitoring");
    }
}

function google_google_cloud_monitoring_core_manager(): GoogleCoreGoogleCloudMonitoringManager
{
    return new GoogleCoreGoogleCloudMonitoringManager();
}
