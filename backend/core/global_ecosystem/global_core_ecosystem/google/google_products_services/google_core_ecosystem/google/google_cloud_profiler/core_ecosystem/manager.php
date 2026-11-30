<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleCloudProfilerCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_profiler");
    }
}

function google_google_cloud_profiler_core_manager(): GoogleCoreGoogleCloudProfilerCoreEcosystemManager
{
    return new GoogleCoreGoogleCloudProfilerCoreEcosystemManager();
}
