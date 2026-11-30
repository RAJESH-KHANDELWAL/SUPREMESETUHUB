<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleSecureSourceManagerCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_secure_source_manager");
    }
}

function google_google_secure_source_manager_core_manager(): GoogleCoreGoogleSecureSourceManagerCoreEcosystemManager
{
    return new GoogleCoreGoogleSecureSourceManagerCoreEcosystemManager();
}
