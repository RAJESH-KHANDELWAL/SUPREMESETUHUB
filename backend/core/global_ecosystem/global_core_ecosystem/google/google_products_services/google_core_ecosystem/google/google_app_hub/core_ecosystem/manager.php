<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleAppHubCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_app_hub");
    }
}

function google_google_app_hub_core_manager(): GoogleCoreGoogleAppHubCoreEcosystemManager
{
    return new GoogleCoreGoogleAppHubCoreEcosystemManager();
}
