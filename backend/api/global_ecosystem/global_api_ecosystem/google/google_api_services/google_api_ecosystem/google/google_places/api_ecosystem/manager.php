<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGooglePlacesManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_places");
    }
}

function google_google_places_api_manager(): GoogleApiGooglePlacesManager
{
    return new GoogleApiGooglePlacesManager();
}
