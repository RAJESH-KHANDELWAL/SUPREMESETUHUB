<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleAiStudioManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_ai_studio");
    }
}

function google_google_ai_studio_api_manager(): GoogleApiGoogleAiStudioManager
{
    return new GoogleApiGoogleAiStudioManager();
}
