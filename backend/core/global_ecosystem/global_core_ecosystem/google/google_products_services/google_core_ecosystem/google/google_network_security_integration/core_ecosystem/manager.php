<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleNetworkSecurityIntegrationCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_network_security_integration");
    }
}

function google_google_network_security_integration_core_manager(): GoogleCoreGoogleNetworkSecurityIntegrationCoreEcosystemManager
{
    return new GoogleCoreGoogleNetworkSecurityIntegrationCoreEcosystemManager();
}
