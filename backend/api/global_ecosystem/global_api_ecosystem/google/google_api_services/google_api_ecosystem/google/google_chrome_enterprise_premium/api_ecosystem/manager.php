<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleChromeEnterprisePremiumCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_chrome_enterprise_premium");
    }
}

function google_google_chrome_enterprise_premium_api_manager(): GoogleApiGoogleChromeEnterprisePremiumCoreEcosystemManager
{
    return new GoogleApiGoogleChromeEnterprisePremiumCoreEcosystemManager();
}
