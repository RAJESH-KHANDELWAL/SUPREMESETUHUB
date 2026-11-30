<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleMigrateToVmsCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_migrate_to_vms");
    }
}

function google_google_migrate_to_vms_core_manager(): GoogleCoreGoogleMigrateToVmsCoreEcosystemManager
{
    return new GoogleCoreGoogleMigrateToVmsCoreEcosystemManager();
}
