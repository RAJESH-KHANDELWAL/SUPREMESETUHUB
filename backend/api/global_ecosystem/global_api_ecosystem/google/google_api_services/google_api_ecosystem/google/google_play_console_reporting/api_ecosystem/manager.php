<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGooglePlayConsoleReportingManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_play_console_reporting");
    }
}

function google_google_play_console_reporting_api_manager(): GoogleApiGooglePlayConsoleReportingManager
{
    return new GoogleApiGooglePlayConsoleReportingManager();
}
