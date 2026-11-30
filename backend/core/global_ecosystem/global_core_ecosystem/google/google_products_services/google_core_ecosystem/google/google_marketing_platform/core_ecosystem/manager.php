<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleMarketingPlatformCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_marketing_platform");
    }
}

function google_google_marketing_platform_core_manager(): GoogleCoreGoogleMarketingPlatformCoreEcosystemManager
{
    return new GoogleCoreGoogleMarketingPlatformCoreEcosystemManager();
}
