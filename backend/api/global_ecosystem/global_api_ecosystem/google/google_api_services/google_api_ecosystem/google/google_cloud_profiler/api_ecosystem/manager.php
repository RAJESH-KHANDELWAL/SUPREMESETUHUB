<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleCloudProfilerCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_profiler");
    }
}

function google_google_cloud_profiler_api_manager(): GoogleApiGoogleCloudProfilerCoreEcosystemManager
{
    return new GoogleApiGoogleCloudProfilerCoreEcosystemManager();
}
