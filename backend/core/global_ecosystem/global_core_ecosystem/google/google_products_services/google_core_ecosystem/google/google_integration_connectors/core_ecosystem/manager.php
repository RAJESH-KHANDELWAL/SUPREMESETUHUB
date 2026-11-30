<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleIntegrationConnectorsCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_integration_connectors");
    }
}

function google_google_integration_connectors_core_manager(): GoogleCoreGoogleIntegrationConnectorsCoreEcosystemManager
{
    return new GoogleCoreGoogleIntegrationConnectorsCoreEcosystemManager();
}
