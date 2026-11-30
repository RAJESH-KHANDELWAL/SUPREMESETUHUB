<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleSecurityCommandCenterCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_security_command_center");
    }
}

function google_google_security_command_center_api_manager(): GoogleApiGoogleSecurityCommandCenterCoreEcosystemManager
{
    return new GoogleApiGoogleSecurityCommandCenterCoreEcosystemManager();
}
