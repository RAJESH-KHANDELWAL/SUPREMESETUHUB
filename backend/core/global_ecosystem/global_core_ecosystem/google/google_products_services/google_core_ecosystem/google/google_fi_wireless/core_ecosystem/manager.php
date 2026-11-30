<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleFiWirelessCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_fi_wireless");
    }
}

function google_google_fi_wireless_core_manager(): GoogleCoreGoogleFiWirelessCoreEcosystemManager
{
    return new GoogleCoreGoogleFiWirelessCoreEcosystemManager();
}
