<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleChromeEnterpriseCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("chrome_enterprise");
    }
}

function google_chrome_enterprise_core_manager(): GoogleCoreGoogleChromeEnterpriseCoreEcosystemManager
{
    return new GoogleCoreGoogleChromeEnterpriseCoreEcosystemManager();
}
