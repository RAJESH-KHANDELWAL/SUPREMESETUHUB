<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleNaturalLanguageManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_natural_language");
    }
}

function google_google_natural_language_api_manager(): GoogleApiGoogleNaturalLanguageManager
{
    return new GoogleApiGoogleNaturalLanguageManager();
}
