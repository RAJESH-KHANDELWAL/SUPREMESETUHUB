<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleLocalServicesAdsCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("local_services_ads");
    }
}

function google_local_services_ads_core_manager(): GoogleCoreGoogleLocalServicesAdsCoreEcosystemManager
{
    return new GoogleCoreGoogleLocalServicesAdsCoreEcosystemManager();
}
