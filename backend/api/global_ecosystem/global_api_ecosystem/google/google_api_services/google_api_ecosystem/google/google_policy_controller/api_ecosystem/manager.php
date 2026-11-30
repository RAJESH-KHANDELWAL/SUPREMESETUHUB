<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGooglePolicyControllerCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_policy_controller");
    }
}

function google_google_policy_controller_api_manager(): GoogleApiGooglePolicyControllerCoreEcosystemManager
{
    return new GoogleApiGooglePolicyControllerCoreEcosystemManager();
}
