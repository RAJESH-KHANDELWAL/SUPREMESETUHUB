<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleTravelManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_travel");
    }
}

function google_google_travel_api_manager(): GoogleApiGoogleTravelManager
{
    return new GoogleApiGoogleTravelManager();
}
