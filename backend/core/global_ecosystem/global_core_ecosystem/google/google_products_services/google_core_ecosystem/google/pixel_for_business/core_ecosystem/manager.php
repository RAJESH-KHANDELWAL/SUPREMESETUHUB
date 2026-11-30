<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGooglePixelForBusinessCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("pixel_for_business");
    }
}

function google_pixel_for_business_core_manager(): GoogleCoreGooglePixelForBusinessCoreEcosystemManager
{
    return new GoogleCoreGooglePixelForBusinessCoreEcosystemManager();
}
