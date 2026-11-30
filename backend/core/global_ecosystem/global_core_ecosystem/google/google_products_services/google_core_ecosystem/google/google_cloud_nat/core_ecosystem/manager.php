<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleCloudNatCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_nat");
    }
}

function google_google_cloud_nat_core_manager(): GoogleCoreGoogleCloudNatCoreEcosystemManager
{
    return new GoogleCoreGoogleCloudNatCoreEcosystemManager();
}
