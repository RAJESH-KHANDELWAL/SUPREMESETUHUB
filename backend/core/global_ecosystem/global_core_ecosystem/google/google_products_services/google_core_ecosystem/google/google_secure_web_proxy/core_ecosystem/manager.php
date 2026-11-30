<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleSecureWebProxyCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_secure_web_proxy");
    }
}

function google_google_secure_web_proxy_core_manager(): GoogleCoreGoogleSecureWebProxyCoreEcosystemManager
{
    return new GoogleCoreGoogleSecureWebProxyCoreEcosystemManager();
}
