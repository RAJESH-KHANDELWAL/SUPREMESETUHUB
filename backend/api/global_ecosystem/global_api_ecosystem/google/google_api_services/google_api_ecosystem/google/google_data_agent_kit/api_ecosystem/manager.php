<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleDataAgentKitCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_data_agent_kit");
    }
}

function google_google_data_agent_kit_api_manager(): GoogleApiGoogleDataAgentKitCoreEcosystemManager
{
    return new GoogleApiGoogleDataAgentKitCoreEcosystemManager();
}
