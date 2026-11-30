<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleCloudSchedulerCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_scheduler");
    }
}

function google_google_cloud_scheduler_api_manager(): GoogleApiGoogleCloudSchedulerCoreEcosystemManager
{
    return new GoogleApiGoogleCloudSchedulerCoreEcosystemManager();
}
