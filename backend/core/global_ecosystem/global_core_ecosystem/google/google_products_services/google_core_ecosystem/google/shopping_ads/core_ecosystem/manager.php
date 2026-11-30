<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleShoppingAdsCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("shopping_ads");
    }
}

function google_shopping_ads_core_manager(): GoogleCoreGoogleShoppingAdsCoreEcosystemManager
{
    return new GoogleCoreGoogleShoppingAdsCoreEcosystemManager();
}
