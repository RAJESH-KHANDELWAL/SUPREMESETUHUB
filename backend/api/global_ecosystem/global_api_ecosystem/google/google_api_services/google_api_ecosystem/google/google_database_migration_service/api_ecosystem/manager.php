<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleDatabaseMigrationServiceCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_database_migration_service");
    }
}

function google_google_database_migration_service_api_manager(): GoogleApiGoogleDatabaseMigrationServiceCoreEcosystemManager
{
    return new GoogleApiGoogleDatabaseMigrationServiceCoreEcosystemManager();
}
