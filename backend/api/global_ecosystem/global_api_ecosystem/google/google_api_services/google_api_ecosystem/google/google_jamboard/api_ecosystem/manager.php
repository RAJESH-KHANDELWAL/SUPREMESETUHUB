<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleJamboardManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_jamboard");
    }
}

function google_google_jamboard_api_manager(): GoogleApiGoogleJamboardManager
{
    return new GoogleApiGoogleJamboardManager();
}
