<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleChromeEnterprisePremiumCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_chrome_enterprise_premium");
    }
}

function google_google_chrome_enterprise_premium_core_manager(): GoogleCoreGoogleChromeEnterprisePremiumCoreEcosystemManager
{
    return new GoogleCoreGoogleChromeEnterprisePremiumCoreEcosystemManager();
}
