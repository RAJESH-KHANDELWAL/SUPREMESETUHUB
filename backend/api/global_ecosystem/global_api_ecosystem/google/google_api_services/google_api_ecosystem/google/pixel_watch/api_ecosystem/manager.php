<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGooglePixelWatchCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("pixel_watch");
    }
}

function google_pixel_watch_api_manager(): GoogleApiGooglePixelWatchCoreEcosystemManager
{
    return new GoogleApiGooglePixelWatchCoreEcosystemManager();
}
