<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleCloudIdsCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_ids");
    }
}

function google_google_cloud_ids_core_manager(): GoogleCoreGoogleCloudIdsCoreEcosystemManager
{
    return new GoogleCoreGoogleCloudIdsCoreEcosystemManager();
}
