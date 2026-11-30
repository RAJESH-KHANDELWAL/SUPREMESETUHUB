<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleConfigConnectorCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_config_connector");
    }
}

function google_google_config_connector_core_manager(): GoogleCoreGoogleConfigConnectorCoreEcosystemManager
{
    return new GoogleCoreGoogleConfigConnectorCoreEcosystemManager();
}
