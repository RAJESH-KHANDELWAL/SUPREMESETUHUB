<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleCloudArmorManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_armor");
    }
}

function google_google_cloud_armor_core_manager(): GoogleCoreGoogleCloudArmorManager
{
    return new GoogleCoreGoogleCloudArmorManager();
}
