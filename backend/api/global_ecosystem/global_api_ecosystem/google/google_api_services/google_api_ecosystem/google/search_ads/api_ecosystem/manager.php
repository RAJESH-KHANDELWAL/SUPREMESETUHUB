<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleSearchAdsCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("search_ads");
    }
}

function google_search_ads_api_manager(): GoogleApiGoogleSearchAdsCoreEcosystemManager
{
    return new GoogleApiGoogleSearchAdsCoreEcosystemManager();
}
