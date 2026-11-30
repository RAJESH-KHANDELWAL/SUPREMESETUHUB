<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleSlidesManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_slides");
    }
}

function google_google_slides_api_manager(): GoogleApiGoogleSlidesManager
{
    return new GoogleApiGoogleSlidesManager();
}
