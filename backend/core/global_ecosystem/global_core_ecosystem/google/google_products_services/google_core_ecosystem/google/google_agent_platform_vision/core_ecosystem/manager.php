<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleAgentPlatformVisionCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_agent_platform_vision");
    }
}

function google_google_agent_platform_vision_core_manager(): GoogleCoreGoogleAgentPlatformVisionCoreEcosystemManager
{
    return new GoogleCoreGoogleAgentPlatformVisionCoreEcosystemManager();
}
