<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleConfigSyncCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_config_sync");
    }
}

function google_google_config_sync_api_manager(): GoogleApiGoogleConfigSyncCoreEcosystemManager
{
    return new GoogleApiGoogleConfigSyncCoreEcosystemManager();
}
