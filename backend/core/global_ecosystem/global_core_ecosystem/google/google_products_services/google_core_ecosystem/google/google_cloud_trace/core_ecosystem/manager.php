<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleCloudTraceCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_trace");
    }
}

function google_google_cloud_trace_core_manager(): GoogleCoreGoogleCloudTraceCoreEcosystemManager
{
    return new GoogleCoreGoogleCloudTraceCoreEcosystemManager();
}
