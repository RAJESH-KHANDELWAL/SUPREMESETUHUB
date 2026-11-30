<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleWorkloadManagerCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_workload_manager");
    }
}

function google_google_workload_manager_core_manager(): GoogleCoreGoogleWorkloadManagerCoreEcosystemManager
{
    return new GoogleCoreGoogleWorkloadManagerCoreEcosystemManager();
}
