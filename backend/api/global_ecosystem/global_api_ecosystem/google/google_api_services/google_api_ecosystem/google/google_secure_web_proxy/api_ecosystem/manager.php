<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleSecureWebProxyCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_secure_web_proxy");
    }
}

function google_google_secure_web_proxy_api_manager(): GoogleApiGoogleSecureWebProxyCoreEcosystemManager
{
    return new GoogleApiGoogleSecureWebProxyCoreEcosystemManager();
}
