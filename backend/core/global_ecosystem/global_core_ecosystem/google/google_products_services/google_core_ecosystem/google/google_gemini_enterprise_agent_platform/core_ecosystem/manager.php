<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleGeminiEnterpriseAgentPlatformCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_gemini_enterprise_agent_platform");
    }
}

function google_google_gemini_enterprise_agent_platform_core_manager(): GoogleCoreGoogleGeminiEnterpriseAgentPlatformCoreEcosystemManager
{
    return new GoogleCoreGoogleGeminiEnterpriseAgentPlatformCoreEcosystemManager();
}
