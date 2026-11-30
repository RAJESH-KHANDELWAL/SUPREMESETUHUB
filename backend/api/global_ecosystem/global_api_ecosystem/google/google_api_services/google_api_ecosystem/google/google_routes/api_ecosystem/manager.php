<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleRoutesManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_routes");
    }
}

function google_google_routes_api_manager(): GoogleApiGoogleRoutesManager
{
    return new GoogleApiGoogleRoutesManager();
}
