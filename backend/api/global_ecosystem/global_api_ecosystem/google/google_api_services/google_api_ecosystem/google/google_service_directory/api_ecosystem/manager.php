<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleServiceDirectoryCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_service_directory");
    }
}

function google_google_service_directory_api_manager(): GoogleApiGoogleServiceDirectoryCoreEcosystemManager
{
    return new GoogleApiGoogleServiceDirectoryCoreEcosystemManager();
}
