<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleServiceInfrastructureCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_service_infrastructure");
    }
}

function google_google_service_infrastructure_core_manager(): GoogleCoreGoogleServiceInfrastructureCoreEcosystemManager
{
    return new GoogleCoreGoogleServiceInfrastructureCoreEcosystemManager();
}
