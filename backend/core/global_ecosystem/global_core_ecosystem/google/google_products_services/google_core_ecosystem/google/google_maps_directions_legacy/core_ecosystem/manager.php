<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleMapsDirectionsLegacyManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_maps_directions_legacy");
    }
}

function google_google_maps_directions_legacy_core_manager(): GoogleCoreGoogleMapsDirectionsLegacyManager
{
    return new GoogleCoreGoogleMapsDirectionsLegacyManager();
}
