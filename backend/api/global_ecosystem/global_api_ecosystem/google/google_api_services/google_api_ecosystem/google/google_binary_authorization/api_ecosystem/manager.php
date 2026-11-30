<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleBinaryAuthorizationCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_binary_authorization");
    }
}

function google_google_binary_authorization_api_manager(): GoogleApiGoogleBinaryAuthorizationCoreEcosystemManager
{
    return new GoogleApiGoogleBinaryAuthorizationCoreEcosystemManager();
}
