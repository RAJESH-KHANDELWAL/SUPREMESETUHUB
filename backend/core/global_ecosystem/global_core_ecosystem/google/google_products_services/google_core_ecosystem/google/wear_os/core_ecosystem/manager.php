<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleWearOsCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("wear_os");
    }
}

function google_wear_os_core_manager(): GoogleCoreGoogleWearOsCoreEcosystemManager
{
    return new GoogleCoreGoogleWearOsCoreEcosystemManager();
}
