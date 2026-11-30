<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleCortexFrameworkCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cortex_framework");
    }
}

function google_google_cortex_framework_core_manager(): GoogleCoreGoogleCortexFrameworkCoreEcosystemManager
{
    return new GoogleCoreGoogleCortexFrameworkCoreEcosystemManager();
}
