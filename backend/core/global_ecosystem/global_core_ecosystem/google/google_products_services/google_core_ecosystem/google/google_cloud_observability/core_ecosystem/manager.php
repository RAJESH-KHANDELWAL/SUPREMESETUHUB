<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleCloudObservabilityCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_observability");
    }
}

function google_google_cloud_observability_core_manager(): GoogleCoreGoogleCloudObservabilityCoreEcosystemManager
{
    return new GoogleCoreGoogleCloudObservabilityCoreEcosystemManager();
}
