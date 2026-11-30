<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGooglePixelTabletCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("pixel_tablet");
    }
}

function google_pixel_tablet_core_manager(): GoogleCoreGooglePixelTabletCoreEcosystemManager
{
    return new GoogleCoreGooglePixelTabletCoreEcosystemManager();
}
