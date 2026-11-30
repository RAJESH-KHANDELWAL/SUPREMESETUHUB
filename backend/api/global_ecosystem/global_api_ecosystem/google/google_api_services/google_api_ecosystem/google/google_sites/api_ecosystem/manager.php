<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleSitesManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_sites");
    }
}

function google_google_sites_api_manager(): GoogleApiGoogleSitesManager
{
    return new GoogleApiGoogleSitesManager();
}
