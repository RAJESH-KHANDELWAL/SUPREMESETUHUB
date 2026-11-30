<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleMapsDirectionsLegacyManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_maps_directions_legacy");
    }
}

function google_google_maps_directions_legacy_api_manager(): GoogleApiGoogleMapsDirectionsLegacyManager
{
    return new GoogleApiGoogleMapsDirectionsLegacyManager();
}
