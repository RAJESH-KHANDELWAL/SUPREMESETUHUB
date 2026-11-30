<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleApplicationIntegrationCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_application_integration");
    }
}

function google_google_application_integration_api_manager(): GoogleApiGoogleApplicationIntegrationCoreEcosystemManager
{
    return new GoogleApiGoogleApplicationIntegrationCoreEcosystemManager();
}
