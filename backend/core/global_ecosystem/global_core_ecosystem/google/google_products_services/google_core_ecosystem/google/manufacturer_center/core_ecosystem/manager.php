<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleManufacturerCenterCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("manufacturer_center");
    }
}

function google_manufacturer_center_core_manager(): GoogleCoreGoogleManufacturerCenterCoreEcosystemManager
{
    return new GoogleCoreGoogleManufacturerCenterCoreEcosystemManager();
}
