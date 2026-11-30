<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleAssuredWorkloadsCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_assured_workloads");
    }
}

function google_google_assured_workloads_core_manager(): GoogleCoreGoogleAssuredWorkloadsCoreEcosystemManager
{
    return new GoogleCoreGoogleAssuredWorkloadsCoreEcosystemManager();
}
