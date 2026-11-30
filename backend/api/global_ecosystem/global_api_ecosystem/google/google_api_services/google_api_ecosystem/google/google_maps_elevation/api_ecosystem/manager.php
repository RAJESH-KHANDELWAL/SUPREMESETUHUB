<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleMapsElevationManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_maps_elevation");
    }
}

function google_google_maps_elevation_api_manager(): GoogleApiGoogleMapsElevationManager
{
    return new GoogleApiGoogleMapsElevationManager();
}
