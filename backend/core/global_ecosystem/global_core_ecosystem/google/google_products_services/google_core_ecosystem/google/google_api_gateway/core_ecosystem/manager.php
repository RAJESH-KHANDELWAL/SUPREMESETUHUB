<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleApiGatewayCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_api_gateway");
    }
}

function google_google_api_gateway_core_manager(): GoogleCoreGoogleApiGatewayCoreEcosystemManager
{
    return new GoogleCoreGoogleApiGatewayCoreEcosystemManager();
}
