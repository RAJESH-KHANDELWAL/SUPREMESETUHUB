<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleServiceUsageCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_service_usage");
    }
}

function google_google_service_usage_core_manager(): GoogleCoreGoogleServiceUsageCoreEcosystemManager
{
    return new GoogleCoreGoogleServiceUsageCoreEcosystemManager();
}
