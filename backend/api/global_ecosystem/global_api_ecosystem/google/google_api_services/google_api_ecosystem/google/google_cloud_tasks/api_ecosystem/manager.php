<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleCloudTasksCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_tasks");
    }
}

function google_google_cloud_tasks_api_manager(): GoogleApiGoogleCloudTasksCoreEcosystemManager
{
    return new GoogleApiGoogleCloudTasksCoreEcosystemManager();
}
