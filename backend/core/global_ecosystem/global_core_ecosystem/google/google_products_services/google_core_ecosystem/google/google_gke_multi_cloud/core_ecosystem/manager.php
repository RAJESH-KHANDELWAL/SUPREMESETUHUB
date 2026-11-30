<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleGkeMultiCloudCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_gke_multi_cloud");
    }
}

function google_google_gke_multi_cloud_core_manager(): GoogleCoreGoogleGkeMultiCloudCoreEcosystemManager
{
    return new GoogleCoreGoogleGkeMultiCloudCoreEcosystemManager();
}
