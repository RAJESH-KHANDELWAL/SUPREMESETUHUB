<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleConfigControllerCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_config_controller");
    }
}

function google_google_config_controller_api_manager(): GoogleApiGoogleConfigControllerCoreEcosystemManager
{
    return new GoogleApiGoogleConfigControllerCoreEcosystemManager();
}
