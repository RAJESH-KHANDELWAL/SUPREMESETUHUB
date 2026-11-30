<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleConfigConnectorCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_config_connector");
    }
}

function google_google_config_connector_api_manager(): GoogleApiGoogleConfigConnectorCoreEcosystemManager
{
    return new GoogleApiGoogleConfigConnectorCoreEcosystemManager();
}
