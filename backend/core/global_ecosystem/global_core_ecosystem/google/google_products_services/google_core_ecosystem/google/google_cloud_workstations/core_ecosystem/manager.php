<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleCloudWorkstationsCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_workstations");
    }
}

function google_google_cloud_workstations_core_manager(): GoogleCoreGoogleCloudWorkstationsCoreEcosystemManager
{
    return new GoogleCoreGoogleCloudWorkstationsCoreEcosystemManager();
}
