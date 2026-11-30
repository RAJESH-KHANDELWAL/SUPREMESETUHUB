<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleCortexFrameworkCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cortex_framework");
    }
}

function google_google_cortex_framework_api_manager(): GoogleApiGoogleCortexFrameworkCoreEcosystemManager
{
    return new GoogleApiGoogleCortexFrameworkCoreEcosystemManager();
}
