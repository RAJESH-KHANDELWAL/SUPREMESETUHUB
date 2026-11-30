<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleSearchAdsCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("search_ads");
    }
}

function google_search_ads_core_manager(): GoogleCoreGoogleSearchAdsCoreEcosystemManager
{
    return new GoogleCoreGoogleSearchAdsCoreEcosystemManager();
}
