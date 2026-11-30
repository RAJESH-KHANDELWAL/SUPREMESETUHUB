<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleTranslateManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_translate");
    }
}

function google_google_translate_api_manager(): GoogleApiGoogleTranslateManager
{
    return new GoogleApiGoogleTranslateManager();
}
