<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleNetworkSecurityIntegrationCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_network_security_integration");
    }
}

function google_google_network_security_integration_api_manager(): GoogleApiGoogleNetworkSecurityIntegrationCoreEcosystemManager
{
    return new GoogleApiGoogleNetworkSecurityIntegrationCoreEcosystemManager();
}
