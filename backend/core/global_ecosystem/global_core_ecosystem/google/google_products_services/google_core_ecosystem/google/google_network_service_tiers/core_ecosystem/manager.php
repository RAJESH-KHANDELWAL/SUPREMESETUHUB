<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleNetworkServiceTiersCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_network_service_tiers");
    }
}

function google_google_network_service_tiers_core_manager(): GoogleCoreGoogleNetworkServiceTiersCoreEcosystemManager
{
    return new GoogleCoreGoogleNetworkServiceTiersCoreEcosystemManager();
}
