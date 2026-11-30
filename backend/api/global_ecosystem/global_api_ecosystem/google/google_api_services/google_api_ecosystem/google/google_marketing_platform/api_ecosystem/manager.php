<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleMarketingPlatformCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_marketing_platform");
    }
}

function google_google_marketing_platform_api_manager(): GoogleApiGoogleMarketingPlatformCoreEcosystemManager
{
    return new GoogleApiGoogleMarketingPlatformCoreEcosystemManager();
}
