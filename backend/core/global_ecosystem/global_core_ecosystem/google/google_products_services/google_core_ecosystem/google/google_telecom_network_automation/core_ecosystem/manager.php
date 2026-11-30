<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleTelecomNetworkAutomationCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_telecom_network_automation");
    }
}

function google_google_telecom_network_automation_core_manager(): GoogleCoreGoogleTelecomNetworkAutomationCoreEcosystemManager
{
    return new GoogleCoreGoogleTelecomNetworkAutomationCoreEcosystemManager();
}
