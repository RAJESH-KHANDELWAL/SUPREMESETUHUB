<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleConfigSyncCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_config_sync");
    }
}

function google_google_config_sync_core_manager(): GoogleCoreGoogleConfigSyncCoreEcosystemManager
{
    return new GoogleCoreGoogleConfigSyncCoreEcosystemManager();
}
