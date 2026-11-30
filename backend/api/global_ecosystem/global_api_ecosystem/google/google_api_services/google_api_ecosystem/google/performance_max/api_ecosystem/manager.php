<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGooglePerformanceMaxCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("performance_max");
    }
}

function google_performance_max_api_manager(): GoogleApiGooglePerformanceMaxCoreEcosystemManager
{
    return new GoogleApiGooglePerformanceMaxCoreEcosystemManager();
}
