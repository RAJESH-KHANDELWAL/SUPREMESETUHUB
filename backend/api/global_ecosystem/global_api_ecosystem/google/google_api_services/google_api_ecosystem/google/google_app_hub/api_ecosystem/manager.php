<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleAppHubCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_app_hub");
    }
}

function google_google_app_hub_api_manager(): GoogleApiGoogleAppHubCoreEcosystemManager
{
    return new GoogleApiGoogleAppHubCoreEcosystemManager();
}
