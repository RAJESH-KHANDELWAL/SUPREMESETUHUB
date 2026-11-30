<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleNetworkIntelligenceCenterCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_network_intelligence_center");
    }
}

function google_google_network_intelligence_center_core_manager(): GoogleCoreGoogleNetworkIntelligenceCenterCoreEcosystemManager
{
    return new GoogleCoreGoogleNetworkIntelligenceCenterCoreEcosystemManager();
}
