<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleNetworkConnectivityCenterCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_network_connectivity_center");
    }
}

function google_google_network_connectivity_center_core_manager(): GoogleCoreGoogleNetworkConnectivityCenterCoreEcosystemManager
{
    return new GoogleCoreGoogleNetworkConnectivityCenterCoreEcosystemManager();
}
