<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleBinaryAuthorizationCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_binary_authorization");
    }
}

function google_google_binary_authorization_core_manager(): GoogleCoreGoogleBinaryAuthorizationCoreEcosystemManager
{
    return new GoogleCoreGoogleBinaryAuthorizationCoreEcosystemManager();
}
