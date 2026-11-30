<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleClusterToolkitCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cluster_toolkit");
    }
}

function google_google_cluster_toolkit_core_manager(): GoogleCoreGoogleClusterToolkitCoreEcosystemManager
{
    return new GoogleCoreGoogleClusterToolkitCoreEcosystemManager();
}
