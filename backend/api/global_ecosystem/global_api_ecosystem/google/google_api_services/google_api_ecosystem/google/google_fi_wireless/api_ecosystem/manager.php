<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleFiWirelessCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_fi_wireless");
    }
}

function google_google_fi_wireless_api_manager(): GoogleApiGoogleFiWirelessCoreEcosystemManager
{
    return new GoogleApiGoogleFiWirelessCoreEcosystemManager();
}
