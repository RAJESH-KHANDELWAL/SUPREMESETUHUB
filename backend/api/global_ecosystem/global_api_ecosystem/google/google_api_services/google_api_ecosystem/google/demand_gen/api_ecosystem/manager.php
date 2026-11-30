<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleDemandGenCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("demand_gen");
    }
}

function google_demand_gen_api_manager(): GoogleApiGoogleDemandGenCoreEcosystemManager
{
    return new GoogleApiGoogleDemandGenCoreEcosystemManager();
}
