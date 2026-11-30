<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleMapsTimeZoneManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_maps_time_zone");
    }
}

function google_google_maps_time_zone_api_manager(): GoogleApiGoogleMapsTimeZoneManager
{
    return new GoogleApiGoogleMapsTimeZoneManager();
}
