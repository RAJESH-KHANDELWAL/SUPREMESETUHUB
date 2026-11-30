<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleClusterDirectorCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cluster_director");
    }
}

function google_google_cluster_director_core_manager(): GoogleCoreGoogleClusterDirectorCoreEcosystemManager
{
    return new GoogleCoreGoogleClusterDirectorCoreEcosystemManager();
}
