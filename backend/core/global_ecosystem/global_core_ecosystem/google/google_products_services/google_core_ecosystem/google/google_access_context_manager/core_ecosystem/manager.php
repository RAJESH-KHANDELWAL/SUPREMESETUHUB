<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleAccessContextManagerCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_access_context_manager");
    }
}

function google_google_access_context_manager_core_manager(): GoogleCoreGoogleAccessContextManagerCoreEcosystemManager
{
    return new GoogleCoreGoogleAccessContextManagerCoreEcosystemManager();
}
