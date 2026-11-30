<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleCloudTpuCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_tpu");
    }
}

function google_google_cloud_tpu_core_manager(): GoogleCoreGoogleCloudTpuCoreEcosystemManager
{
    return new GoogleCoreGoogleCloudTpuCoreEcosystemManager();
}
