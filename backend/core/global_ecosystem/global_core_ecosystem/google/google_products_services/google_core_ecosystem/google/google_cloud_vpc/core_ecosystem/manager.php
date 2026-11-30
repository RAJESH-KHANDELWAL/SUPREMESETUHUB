<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleCloudVpcManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_vpc");
    }
}

function google_google_cloud_vpc_core_manager(): GoogleCoreGoogleCloudVpcManager
{
    return new GoogleCoreGoogleCloudVpcManager();
}
