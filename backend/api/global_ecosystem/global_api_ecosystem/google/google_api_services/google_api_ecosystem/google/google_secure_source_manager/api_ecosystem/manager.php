<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleSecureSourceManagerCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_secure_source_manager");
    }
}

function google_google_secure_source_manager_api_manager(): GoogleApiGoogleSecureSourceManagerCoreEcosystemManager
{
    return new GoogleApiGoogleSecureSourceManagerCoreEcosystemManager();
}
