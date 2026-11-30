<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleCloudArmorManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_armor");
    }
}

function google_google_cloud_armor_api_manager(): GoogleApiGoogleCloudArmorManager
{
    return new GoogleApiGoogleCloudArmorManager();
}
