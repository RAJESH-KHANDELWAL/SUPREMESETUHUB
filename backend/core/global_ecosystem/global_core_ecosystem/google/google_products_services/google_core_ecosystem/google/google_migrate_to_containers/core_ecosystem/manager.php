<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleMigrateToContainersCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_migrate_to_containers");
    }
}

function google_google_migrate_to_containers_core_manager(): GoogleCoreGoogleMigrateToContainersCoreEcosystemManager
{
    return new GoogleCoreGoogleMigrateToContainersCoreEcosystemManager();
}
