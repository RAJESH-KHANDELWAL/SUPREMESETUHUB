<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleDatabaseMigrationServiceCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_database_migration_service");
    }
}

function google_google_database_migration_service_core_manager(): GoogleCoreGoogleDatabaseMigrationServiceCoreEcosystemManager
{
    return new GoogleCoreGoogleDatabaseMigrationServiceCoreEcosystemManager();
}
