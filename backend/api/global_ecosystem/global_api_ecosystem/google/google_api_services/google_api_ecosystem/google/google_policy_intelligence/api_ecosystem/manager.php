<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGooglePolicyIntelligenceCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_policy_intelligence");
    }
}

function google_google_policy_intelligence_api_manager(): GoogleApiGooglePolicyIntelligenceCoreEcosystemManager
{
    return new GoogleApiGooglePolicyIntelligenceCoreEcosystemManager();
}
