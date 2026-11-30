<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleCloudVpcManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_vpc");
    }
}

function google_google_cloud_vpc_api_manager(): GoogleApiGoogleCloudVpcManager
{
    return new GoogleApiGoogleCloudVpcManager();
}
