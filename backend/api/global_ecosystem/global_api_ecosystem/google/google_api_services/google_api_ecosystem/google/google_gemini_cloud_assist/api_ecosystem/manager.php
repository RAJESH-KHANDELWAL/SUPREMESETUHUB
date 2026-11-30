<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleGeminiCloudAssistCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_gemini_cloud_assist");
    }
}

function google_google_gemini_cloud_assist_api_manager(): GoogleApiGoogleGeminiCloudAssistCoreEcosystemManager
{
    return new GoogleApiGoogleGeminiCloudAssistCoreEcosystemManager();
}
