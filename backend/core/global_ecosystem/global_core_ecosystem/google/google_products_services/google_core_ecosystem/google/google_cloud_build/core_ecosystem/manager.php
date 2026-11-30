<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleCloudBuildManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_build");
    }
}

function google_google_cloud_build_core_manager(): GoogleCoreGoogleCloudBuildManager
{
    return new GoogleCoreGoogleCloudBuildManager();
}
