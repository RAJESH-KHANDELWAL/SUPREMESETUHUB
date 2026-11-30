<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleGeminiEnterpriseAgentPlatformCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_gemini_enterprise_agent_platform");
    }
}

function google_google_gemini_enterprise_agent_platform_api_manager(): GoogleApiGoogleGeminiEnterpriseAgentPlatformCoreEcosystemManager
{
    return new GoogleApiGoogleGeminiEnterpriseAgentPlatformCoreEcosystemManager();
}
