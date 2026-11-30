<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleCloudTasksCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_tasks");
    }
}

function google_google_cloud_tasks_core_manager(): GoogleCoreGoogleCloudTasksCoreEcosystemManager
{
    return new GoogleCoreGoogleCloudTasksCoreEcosystemManager();
}
