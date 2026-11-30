<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleNetworkIntelligenceCenterCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_network_intelligence_center");
    }
}

function google_google_network_intelligence_center_api_manager(): GoogleApiGoogleNetworkIntelligenceCenterCoreEcosystemManager
{
    return new GoogleApiGoogleNetworkIntelligenceCenterCoreEcosystemManager();
}
