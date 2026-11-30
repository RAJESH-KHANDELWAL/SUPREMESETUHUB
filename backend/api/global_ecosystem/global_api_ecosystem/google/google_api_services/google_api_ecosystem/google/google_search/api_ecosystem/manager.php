<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleSearchManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_search");
    }
}

function google_google_search_api_manager(): GoogleApiGoogleSearchManager
{
    return new GoogleApiGoogleSearchManager();
}
