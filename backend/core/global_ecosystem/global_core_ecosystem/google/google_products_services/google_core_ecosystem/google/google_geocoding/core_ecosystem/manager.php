<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleGeocodingManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_geocoding");
    }
}

function google_google_geocoding_core_manager(): GoogleCoreGoogleGeocodingManager
{
    return new GoogleCoreGoogleGeocodingManager();
}
