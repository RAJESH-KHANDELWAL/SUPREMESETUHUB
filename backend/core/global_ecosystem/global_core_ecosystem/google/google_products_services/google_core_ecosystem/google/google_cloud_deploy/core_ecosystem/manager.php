<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleCloudDeployCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_deploy");
    }
}

function google_google_cloud_deploy_core_manager(): GoogleCoreGoogleCloudDeployCoreEcosystemManager
{
    return new GoogleCoreGoogleCloudDeployCoreEcosystemManager();
}
