<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleAccessContextManagerCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_access_context_manager");
    }
}

function google_google_access_context_manager_api_manager(): GoogleApiGoogleAccessContextManagerCoreEcosystemManager
{
    return new GoogleApiGoogleAccessContextManagerCoreEcosystemManager();
}
