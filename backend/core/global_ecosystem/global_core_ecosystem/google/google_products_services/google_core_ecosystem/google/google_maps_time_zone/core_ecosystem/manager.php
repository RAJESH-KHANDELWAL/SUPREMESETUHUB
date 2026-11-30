<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleMapsTimeZoneManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_maps_time_zone");
    }
}

function google_google_maps_time_zone_core_manager(): GoogleCoreGoogleMapsTimeZoneManager
{
    return new GoogleCoreGoogleMapsTimeZoneManager();
}
