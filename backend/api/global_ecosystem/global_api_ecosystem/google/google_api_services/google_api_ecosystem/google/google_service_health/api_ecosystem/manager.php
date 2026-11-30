<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleServiceHealthCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_service_health");
    }
}

function google_google_service_health_api_manager(): GoogleApiGoogleServiceHealthCoreEcosystemManager
{
    return new GoogleApiGoogleServiceHealthCoreEcosystemManager();
}
