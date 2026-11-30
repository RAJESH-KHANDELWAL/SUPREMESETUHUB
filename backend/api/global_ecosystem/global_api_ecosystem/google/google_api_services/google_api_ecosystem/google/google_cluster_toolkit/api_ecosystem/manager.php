<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleClusterToolkitCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cluster_toolkit");
    }
}

function google_google_cluster_toolkit_api_manager(): GoogleApiGoogleClusterToolkitCoreEcosystemManager
{
    return new GoogleApiGoogleClusterToolkitCoreEcosystemManager();
}
