<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleBlockchainAnalyticsCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_blockchain_analytics");
    }
}

function google_google_blockchain_analytics_core_manager(): GoogleCoreGoogleBlockchainAnalyticsCoreEcosystemManager
{
    return new GoogleCoreGoogleBlockchainAnalyticsCoreEcosystemManager();
}
