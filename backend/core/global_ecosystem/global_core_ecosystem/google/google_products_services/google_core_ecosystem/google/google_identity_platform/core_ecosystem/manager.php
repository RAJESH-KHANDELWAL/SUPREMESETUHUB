<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleIdentityPlatformCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_identity_platform");
    }
}

function google_google_identity_platform_core_manager(): GoogleCoreGoogleIdentityPlatformCoreEcosystemManager
{
    return new GoogleCoreGoogleIdentityPlatformCoreEcosystemManager();
}
