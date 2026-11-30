<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleAssuredWorkloadsCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_assured_workloads");
    }
}

function google_google_assured_workloads_api_manager(): GoogleApiGoogleAssuredWorkloadsCoreEcosystemManager
{
    return new GoogleApiGoogleAssuredWorkloadsCoreEcosystemManager();
}
