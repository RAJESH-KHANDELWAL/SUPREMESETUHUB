<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleKeepManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_keep");
    }
}

function google_google_keep_api_manager(): GoogleApiGoogleKeepManager
{
    return new GoogleApiGoogleKeepManager();
}
