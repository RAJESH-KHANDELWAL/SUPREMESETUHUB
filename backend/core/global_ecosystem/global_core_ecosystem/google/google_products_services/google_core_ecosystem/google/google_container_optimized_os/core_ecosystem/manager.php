<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleContainerOptimizedOsCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_container_optimized_os");
    }
}

function google_google_container_optimized_os_core_manager(): GoogleCoreGoogleContainerOptimizedOsCoreEcosystemManager
{
    return new GoogleCoreGoogleContainerOptimizedOsCoreEcosystemManager();
}
