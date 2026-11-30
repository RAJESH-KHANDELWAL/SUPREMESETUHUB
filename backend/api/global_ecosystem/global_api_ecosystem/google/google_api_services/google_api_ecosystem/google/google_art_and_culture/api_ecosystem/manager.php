<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleArtAndCultureManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_art_and_culture");
    }
}

function google_google_art_and_culture_api_manager(): GoogleApiGoogleArtAndCultureManager
{
    return new GoogleApiGoogleArtAndCultureManager();
}
