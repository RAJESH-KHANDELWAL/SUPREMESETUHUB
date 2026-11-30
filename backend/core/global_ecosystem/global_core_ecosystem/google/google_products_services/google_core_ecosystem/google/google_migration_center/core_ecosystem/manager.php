<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleMigrationCenterCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_migration_center");
    }
}

function google_google_migration_center_core_manager(): GoogleCoreGoogleMigrationCenterCoreEcosystemManager
{
    return new GoogleCoreGoogleMigrationCenterCoreEcosystemManager();
}
