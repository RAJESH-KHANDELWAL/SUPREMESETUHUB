<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleServiceCatalogCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_service_catalog");
    }
}

function google_google_service_catalog_api_manager(): GoogleApiGoogleServiceCatalogCoreEcosystemManager
{
    return new GoogleApiGoogleServiceCatalogCoreEcosystemManager();
}
