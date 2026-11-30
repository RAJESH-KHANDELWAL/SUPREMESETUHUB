<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleDemandGenCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("demand_gen");
    }
}

function google_demand_gen_core_manager(): GoogleCoreGoogleDemandGenCoreEcosystemManager
{
    return new GoogleCoreGoogleDemandGenCoreEcosystemManager();
}
