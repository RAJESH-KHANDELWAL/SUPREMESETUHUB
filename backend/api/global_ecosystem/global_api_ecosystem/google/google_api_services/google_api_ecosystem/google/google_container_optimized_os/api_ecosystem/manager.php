<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleContainerOptimizedOsCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_container_optimized_os");
    }
}

function google_google_container_optimized_os_api_manager(): GoogleApiGoogleContainerOptimizedOsCoreEcosystemManager
{
    return new GoogleApiGoogleContainerOptimizedOsCoreEcosystemManager();
}
