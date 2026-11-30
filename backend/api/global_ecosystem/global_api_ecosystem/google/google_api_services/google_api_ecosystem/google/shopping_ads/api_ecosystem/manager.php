<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleShoppingAdsCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("shopping_ads");
    }
}

function google_shopping_ads_api_manager(): GoogleApiGoogleShoppingAdsCoreEcosystemManager
{
    return new GoogleApiGoogleShoppingAdsCoreEcosystemManager();
}
