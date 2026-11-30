<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleNetworkServiceTiersCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_network_service_tiers");
    }
}

function google_google_network_service_tiers_api_manager(): GoogleApiGoogleNetworkServiceTiersCoreEcosystemManager
{
    return new GoogleApiGoogleNetworkServiceTiersCoreEcosystemManager();
}
