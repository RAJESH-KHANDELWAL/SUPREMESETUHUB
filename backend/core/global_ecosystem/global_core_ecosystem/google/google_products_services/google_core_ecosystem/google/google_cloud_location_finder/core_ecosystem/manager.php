<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleCloudLocationFinderCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_location_finder");
    }
}

function google_google_cloud_location_finder_core_manager(): GoogleCoreGoogleCloudLocationFinderCoreEcosystemManager
{
    return new GoogleCoreGoogleCloudLocationFinderCoreEcosystemManager();
}
