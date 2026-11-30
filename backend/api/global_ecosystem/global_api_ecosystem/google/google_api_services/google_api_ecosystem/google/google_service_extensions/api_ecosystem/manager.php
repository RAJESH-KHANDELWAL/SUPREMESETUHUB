<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleServiceExtensionsCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_service_extensions");
    }
}

function google_google_service_extensions_api_manager(): GoogleApiGoogleServiceExtensionsCoreEcosystemManager
{
    return new GoogleApiGoogleServiceExtensionsCoreEcosystemManager();
}
