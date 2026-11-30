<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGooglePixelTabletCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("pixel_tablet");
    }
}

function google_pixel_tablet_api_manager(): GoogleApiGooglePixelTabletCoreEcosystemManager
{
    return new GoogleApiGooglePixelTabletCoreEcosystemManager();
}
