<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGooglePixelForBusinessCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("pixel_for_business");
    }
}

function google_pixel_for_business_api_manager(): GoogleApiGooglePixelForBusinessCoreEcosystemManager
{
    return new GoogleApiGooglePixelForBusinessCoreEcosystemManager();
}
