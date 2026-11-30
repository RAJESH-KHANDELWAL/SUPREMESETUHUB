<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleCloudSourceRepositoriesCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_source_repositories");
    }
}

function google_google_cloud_source_repositories_core_manager(): GoogleCoreGoogleCloudSourceRepositoriesCoreEcosystemManager
{
    return new GoogleCoreGoogleCloudSourceRepositoriesCoreEcosystemManager();
}
