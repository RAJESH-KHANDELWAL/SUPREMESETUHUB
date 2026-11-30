<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleIntegrationConnectorsCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_integration_connectors");
    }
}

function google_google_integration_connectors_api_manager(): GoogleApiGoogleIntegrationConnectorsCoreEcosystemManager
{
    return new GoogleApiGoogleIntegrationConnectorsCoreEcosystemManager();
}
