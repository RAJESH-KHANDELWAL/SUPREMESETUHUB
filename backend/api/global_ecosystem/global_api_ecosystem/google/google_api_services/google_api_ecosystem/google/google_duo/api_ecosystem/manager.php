<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleDuoManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_duo");
    }
}

function google_google_duo_api_manager(): GoogleApiGoogleDuoManager
{
    return new GoogleApiGoogleDuoManager();
}
