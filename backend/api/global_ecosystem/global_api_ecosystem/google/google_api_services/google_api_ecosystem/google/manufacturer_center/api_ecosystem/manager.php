<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleManufacturerCenterCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("manufacturer_center");
    }
}

function google_manufacturer_center_api_manager(): GoogleApiGoogleManufacturerCenterCoreEcosystemManager
{
    return new GoogleApiGoogleManufacturerCenterCoreEcosystemManager();
}
