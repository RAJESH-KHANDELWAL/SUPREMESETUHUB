<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleGeminiManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_gemini");
    }
}

function google_google_gemini_api_manager(): GoogleApiGoogleGeminiManager
{
    return new GoogleApiGoogleGeminiManager();
}
