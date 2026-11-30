<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleApiGatewayCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_api_gateway");
    }
}

function google_google_api_gateway_api_manager(): GoogleApiGoogleApiGatewayCoreEcosystemManager
{
    return new GoogleApiGoogleApiGatewayCoreEcosystemManager();
}
