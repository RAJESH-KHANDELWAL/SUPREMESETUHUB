<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleCloudRouterCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_router");
    }
}

function google_google_cloud_router_core_manager(): GoogleCoreGoogleCloudRouterCoreEcosystemManager
{
    return new GoogleCoreGoogleCloudRouterCoreEcosystemManager();
}
