<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleResourceManagerCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_resource_manager");
    }
}

function google_google_resource_manager_api_manager(): GoogleApiGoogleResourceManagerCoreEcosystemManager
{
    return new GoogleApiGoogleResourceManagerCoreEcosystemManager();
}
