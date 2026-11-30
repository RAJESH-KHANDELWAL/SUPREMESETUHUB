<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleIdentityAwareProxyCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_identity_aware_proxy");
    }
}

function google_google_identity_aware_proxy_api_manager(): GoogleApiGoogleIdentityAwareProxyCoreEcosystemManager
{
    return new GoogleApiGoogleIdentityAwareProxyCoreEcosystemManager();
}
