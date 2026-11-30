<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleCloudServiceMeshCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_service_mesh");
    }
}

function google_google_cloud_service_mesh_core_manager(): GoogleCoreGoogleCloudServiceMeshCoreEcosystemManager
{
    return new GoogleCoreGoogleCloudServiceMeshCoreEcosystemManager();
}
