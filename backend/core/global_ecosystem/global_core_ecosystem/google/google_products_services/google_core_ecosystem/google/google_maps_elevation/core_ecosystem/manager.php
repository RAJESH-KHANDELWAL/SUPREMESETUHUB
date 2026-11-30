<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleMapsElevationManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_maps_elevation");
    }
}

function google_google_maps_elevation_core_manager(): GoogleCoreGoogleMapsElevationManager
{
    return new GoogleCoreGoogleMapsElevationManager();
}
