<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleMainframeConnectorCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_mainframe_connector");
    }
}

function google_google_mainframe_connector_core_manager(): GoogleCoreGoogleMainframeConnectorCoreEcosystemManager
{
    return new GoogleCoreGoogleMainframeConnectorCoreEcosystemManager();
}
