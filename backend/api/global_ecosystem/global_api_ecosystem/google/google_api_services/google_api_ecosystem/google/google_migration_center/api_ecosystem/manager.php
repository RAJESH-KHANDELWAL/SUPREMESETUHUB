<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleMigrationCenterCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_migration_center");
    }
}

function google_google_migration_center_api_manager(): GoogleApiGoogleMigrationCenterCoreEcosystemManager
{
    return new GoogleApiGoogleMigrationCenterCoreEcosystemManager();
}
