<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleWorkloadManagerCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_workload_manager");
    }
}

function google_google_workload_manager_api_manager(): GoogleApiGoogleWorkloadManagerCoreEcosystemManager
{
    return new GoogleApiGoogleWorkloadManagerCoreEcosystemManager();
}
