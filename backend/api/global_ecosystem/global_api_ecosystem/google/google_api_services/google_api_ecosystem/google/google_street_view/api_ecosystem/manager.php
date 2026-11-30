<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleStreetViewManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_street_view");
    }
}

function google_google_street_view_api_manager(): GoogleApiGoogleStreetViewManager
{
    return new GoogleApiGoogleStreetViewManager();
}
