<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleResourceManagerCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_resource_manager");
    }
}

function google_google_resource_manager_core_manager(): GoogleCoreGoogleResourceManagerCoreEcosystemManager
{
    return new GoogleCoreGoogleResourceManagerCoreEcosystemManager();
}
