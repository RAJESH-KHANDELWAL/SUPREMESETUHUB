<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleMigrateToContainersCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_migrate_to_containers");
    }
}

function google_google_migrate_to_containers_api_manager(): GoogleApiGoogleMigrateToContainersCoreEcosystemManager
{
    return new GoogleApiGoogleMigrateToContainersCoreEcosystemManager();
}
