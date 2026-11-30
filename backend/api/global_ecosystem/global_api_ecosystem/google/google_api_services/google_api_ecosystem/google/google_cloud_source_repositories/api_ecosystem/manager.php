<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleCloudSourceRepositoriesCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_source_repositories");
    }
}

function google_google_cloud_source_repositories_api_manager(): GoogleApiGoogleCloudSourceRepositoriesCoreEcosystemManager
{
    return new GoogleApiGoogleCloudSourceRepositoriesCoreEcosystemManager();
}
