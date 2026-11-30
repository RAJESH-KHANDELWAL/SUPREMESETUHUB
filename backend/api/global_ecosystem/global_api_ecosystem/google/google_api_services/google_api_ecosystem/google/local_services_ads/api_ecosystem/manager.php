<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleLocalServicesAdsCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("local_services_ads");
    }
}

function google_local_services_ads_api_manager(): GoogleApiGoogleLocalServicesAdsCoreEcosystemManager
{
    return new GoogleApiGoogleLocalServicesAdsCoreEcosystemManager();
}
