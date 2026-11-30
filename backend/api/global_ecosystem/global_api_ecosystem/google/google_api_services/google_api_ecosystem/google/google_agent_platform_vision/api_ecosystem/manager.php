<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleAgentPlatformVisionCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_agent_platform_vision");
    }
}

function google_google_agent_platform_vision_api_manager(): GoogleApiGoogleAgentPlatformVisionCoreEcosystemManager
{
    return new GoogleApiGoogleAgentPlatformVisionCoreEcosystemManager();
}
