<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGooglePolicyIntelligenceCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_policy_intelligence");
    }
}

function google_google_policy_intelligence_core_manager(): GoogleCoreGooglePolicyIntelligenceCoreEcosystemManager
{
    return new GoogleCoreGooglePolicyIntelligenceCoreEcosystemManager();
}
