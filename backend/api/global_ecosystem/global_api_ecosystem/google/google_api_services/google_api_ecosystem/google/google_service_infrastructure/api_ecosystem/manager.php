<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleServiceInfrastructureCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_service_infrastructure");
    }
}

function google_google_service_infrastructure_api_manager(): GoogleApiGoogleServiceInfrastructureCoreEcosystemManager
{
    return new GoogleApiGoogleServiceInfrastructureCoreEcosystemManager();
}
