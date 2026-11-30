<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleWebCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_web");
    }
}

function google_google_web_core_manager(): GoogleCoreGoogleWebCoreEcosystemManager
{
    return new GoogleCoreGoogleWebCoreEcosystemManager();
}
