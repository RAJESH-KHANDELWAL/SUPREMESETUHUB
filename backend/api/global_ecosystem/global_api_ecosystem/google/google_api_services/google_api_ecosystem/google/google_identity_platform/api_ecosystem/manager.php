<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleIdentityPlatformCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_identity_platform");
    }
}

function google_google_identity_platform_api_manager(): GoogleApiGoogleIdentityPlatformCoreEcosystemManager
{
    return new GoogleApiGoogleIdentityPlatformCoreEcosystemManager();
}
