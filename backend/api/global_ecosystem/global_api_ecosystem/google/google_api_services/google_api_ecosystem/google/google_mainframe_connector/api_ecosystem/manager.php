<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleMainframeConnectorCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_mainframe_connector");
    }
}

function google_google_mainframe_connector_api_manager(): GoogleApiGoogleMainframeConnectorCoreEcosystemManager
{
    return new GoogleApiGoogleMainframeConnectorCoreEcosystemManager();
}
