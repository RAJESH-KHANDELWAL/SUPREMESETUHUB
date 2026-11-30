<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGooglePixelWatchCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("pixel_watch");
    }
}

function google_pixel_watch_core_manager(): GoogleCoreGooglePixelWatchCoreEcosystemManager
{
    return new GoogleCoreGooglePixelWatchCoreEcosystemManager();
}
