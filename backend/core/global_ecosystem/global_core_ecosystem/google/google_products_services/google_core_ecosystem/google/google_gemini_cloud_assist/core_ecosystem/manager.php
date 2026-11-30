<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleGeminiCloudAssistCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_gemini_cloud_assist");
    }
}

function google_google_gemini_cloud_assist_core_manager(): GoogleCoreGoogleGeminiCloudAssistCoreEcosystemManager
{
    return new GoogleCoreGoogleGeminiCloudAssistCoreEcosystemManager();
}
