<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleBlockchainAnalyticsCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_blockchain_analytics");
    }
}

function google_google_blockchain_analytics_api_manager(): GoogleApiGoogleBlockchainAnalyticsCoreEcosystemManager
{
    return new GoogleApiGoogleBlockchainAnalyticsCoreEcosystemManager();
}
