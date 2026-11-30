<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleConfigControllerCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_config_controller");
    }
}

function google_google_config_controller_core_manager(): GoogleCoreGoogleConfigControllerCoreEcosystemManager
{
    return new GoogleCoreGoogleConfigControllerCoreEcosystemManager();
}
