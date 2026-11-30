<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleServiceCatalogCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_service_catalog");
    }
}

function google_google_service_catalog_core_manager(): GoogleCoreGoogleServiceCatalogCoreEcosystemManager
{
    return new GoogleCoreGoogleServiceCatalogCoreEcosystemManager();
}
