<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleCloudCdnManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_cdn");
    }
}

function google_google_cloud_cdn_core_manager(): GoogleCoreGoogleCloudCdnManager
{
    return new GoogleCoreGoogleCloudCdnManager();
}
