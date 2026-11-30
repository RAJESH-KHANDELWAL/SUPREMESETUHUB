<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleDataAgentKitCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_data_agent_kit");
    }
}

function google_google_data_agent_kit_core_manager(): GoogleCoreGoogleDataAgentKitCoreEcosystemManager
{
    return new GoogleCoreGoogleDataAgentKitCoreEcosystemManager();
}
