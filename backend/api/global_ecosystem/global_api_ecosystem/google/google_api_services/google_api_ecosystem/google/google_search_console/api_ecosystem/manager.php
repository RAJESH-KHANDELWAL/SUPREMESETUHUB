<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleSearchConsoleManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_search_console");
    }
}

function google_google_search_console_api_manager(): GoogleApiGoogleSearchConsoleManager
{
    return new GoogleApiGoogleSearchConsoleManager();
}
