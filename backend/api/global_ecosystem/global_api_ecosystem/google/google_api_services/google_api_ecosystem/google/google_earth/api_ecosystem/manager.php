<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleEarthManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_earth");
    }
}

function google_google_earth_api_manager(): GoogleApiGoogleEarthManager
{
    return new GoogleApiGoogleEarthManager();
}
