<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleHomeCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_home");
    }
}

function google_google_home_core_manager(): GoogleCoreGoogleHomeCoreEcosystemManager
{
    return new GoogleCoreGoogleHomeCoreEcosystemManager();
}
