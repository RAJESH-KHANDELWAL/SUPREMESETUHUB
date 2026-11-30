<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleServiceExtensionsCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_service_extensions");
    }
}

function google_google_service_extensions_core_manager(): GoogleCoreGoogleServiceExtensionsCoreEcosystemManager
{
    return new GoogleCoreGoogleServiceExtensionsCoreEcosystemManager();
}
