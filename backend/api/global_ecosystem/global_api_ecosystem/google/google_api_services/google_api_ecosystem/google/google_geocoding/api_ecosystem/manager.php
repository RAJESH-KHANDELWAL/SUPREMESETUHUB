<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleGeocodingManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_geocoding");
    }
}

function google_google_geocoding_api_manager(): GoogleApiGoogleGeocodingManager
{
    return new GoogleApiGoogleGeocodingManager();
}
