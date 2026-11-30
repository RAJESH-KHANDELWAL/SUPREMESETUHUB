<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleChromeCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("chrome");
    }
}

function google_chrome_core_manager(): GoogleCoreGoogleChromeCoreEcosystemManager
{
    return new GoogleCoreGoogleChromeCoreEcosystemManager();
}
