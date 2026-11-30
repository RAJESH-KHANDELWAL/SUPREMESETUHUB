<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGooglePerformanceMaxCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("performance_max");
    }
}

function google_performance_max_core_manager(): GoogleCoreGooglePerformanceMaxCoreEcosystemManager
{
    return new GoogleCoreGooglePerformanceMaxCoreEcosystemManager();
}
