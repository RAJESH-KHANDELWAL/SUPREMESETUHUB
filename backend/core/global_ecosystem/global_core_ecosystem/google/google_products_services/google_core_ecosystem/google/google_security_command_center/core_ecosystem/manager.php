<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleSecurityCommandCenterCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_security_command_center");
    }
}

function google_google_security_command_center_core_manager(): GoogleCoreGoogleSecurityCommandCenterCoreEcosystemManager
{
    return new GoogleCoreGoogleSecurityCommandCenterCoreEcosystemManager();
}
