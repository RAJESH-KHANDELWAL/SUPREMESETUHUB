<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleSecureAccessCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_secure_access");
    }
}

function google_google_secure_access_core_manager(): GoogleCoreGoogleSecureAccessCoreEcosystemManager
{
    return new GoogleCoreGoogleSecureAccessCoreEcosystemManager();
}
