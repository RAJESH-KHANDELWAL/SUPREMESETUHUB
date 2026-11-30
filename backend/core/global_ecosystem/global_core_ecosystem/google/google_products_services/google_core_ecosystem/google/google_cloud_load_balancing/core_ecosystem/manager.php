<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleCloudLoadBalancingManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_load_balancing");
    }
}

function google_google_cloud_load_balancing_core_manager(): GoogleCoreGoogleCloudLoadBalancingManager
{
    return new GoogleCoreGoogleCloudLoadBalancingManager();
}
