<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleBuildpacksCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_buildpacks");
    }
}

function google_google_buildpacks_core_manager(): GoogleCoreGoogleBuildpacksCoreEcosystemManager
{
    return new GoogleCoreGoogleBuildpacksCoreEcosystemManager();
}
