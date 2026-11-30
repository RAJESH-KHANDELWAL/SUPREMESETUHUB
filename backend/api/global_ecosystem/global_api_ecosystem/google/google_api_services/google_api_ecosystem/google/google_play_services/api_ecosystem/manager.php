<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGooglePlayServicesManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_play_services");
    }
}

function google_google_play_services_api_manager(): GoogleApiGooglePlayServicesManager
{
    return new GoogleApiGooglePlayServicesManager();
}
