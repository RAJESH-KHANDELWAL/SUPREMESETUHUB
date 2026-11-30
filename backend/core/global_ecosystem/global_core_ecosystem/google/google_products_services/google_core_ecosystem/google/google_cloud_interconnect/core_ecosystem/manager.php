<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleCloudInterconnectCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_interconnect");
    }
}

function google_google_cloud_interconnect_core_manager(): GoogleCoreGoogleCloudInterconnectCoreEcosystemManager
{
    return new GoogleCoreGoogleCloudInterconnectCoreEcosystemManager();
}
