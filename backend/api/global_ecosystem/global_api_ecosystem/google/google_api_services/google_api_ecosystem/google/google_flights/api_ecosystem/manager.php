<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleFlightsManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_flights");
    }
}

function google_google_flights_api_manager(): GoogleApiGoogleFlightsManager
{
    return new GoogleApiGoogleFlightsManager();
}
