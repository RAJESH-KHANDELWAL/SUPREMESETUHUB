<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleCloudLoadBalancingManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_load_balancing");
    }
}

function google_google_cloud_load_balancing_api_manager(): GoogleApiGoogleCloudLoadBalancingManager
{
    return new GoogleApiGoogleCloudLoadBalancingManager();
}
