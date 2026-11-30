<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleServiceDirectoryCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_service_directory");
    }
}

function google_google_service_directory_core_manager(): GoogleCoreGoogleServiceDirectoryCoreEcosystemManager
{
    return new GoogleCoreGoogleServiceDirectoryCoreEcosystemManager();
}
