<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleServiceHealthCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_service_health");
    }
}

function google_google_service_health_core_manager(): GoogleCoreGoogleServiceHealthCoreEcosystemManager
{
    return new GoogleCoreGoogleServiceHealthCoreEcosystemManager();
}
