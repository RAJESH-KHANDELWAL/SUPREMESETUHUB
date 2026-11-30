<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleOneManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_one");
    }
}

function google_google_one_api_manager(): GoogleApiGoogleOneManager
{
    return new GoogleApiGoogleOneManager();
}
