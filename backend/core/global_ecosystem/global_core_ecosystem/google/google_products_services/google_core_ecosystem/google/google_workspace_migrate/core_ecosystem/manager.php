<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleWorkspaceMigrateManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_workspace_migrate");
    }
}

function google_google_workspace_migrate_core_manager(): GoogleCoreGoogleWorkspaceMigrateManager
{
    return new GoogleCoreGoogleWorkspaceMigrateManager();
}
