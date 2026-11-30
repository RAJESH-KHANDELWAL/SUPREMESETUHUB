<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleSecureAccessCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_secure_access");
    }
}

function google_google_secure_access_api_manager(): GoogleApiGoogleSecureAccessCoreEcosystemManager
{
    return new GoogleApiGoogleSecureAccessCoreEcosystemManager();
}
