<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleClusterDirectorCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cluster_director");
    }
}

function google_google_cluster_director_api_manager(): GoogleApiGoogleClusterDirectorCoreEcosystemManager
{
    return new GoogleApiGoogleClusterDirectorCoreEcosystemManager();
}
