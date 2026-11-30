<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleIdentityAwareProxyCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_identity_aware_proxy");
    }
}

function google_google_identity_aware_proxy_core_manager(): GoogleCoreGoogleIdentityAwareProxyCoreEcosystemManager
{
    return new GoogleCoreGoogleIdentityAwareProxyCoreEcosystemManager();
}
