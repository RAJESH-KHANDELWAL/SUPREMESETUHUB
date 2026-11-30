<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleWorkspaceMigrateManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_workspace_migrate");
    }
}

function google_google_workspace_migrate_api_manager(): GoogleApiGoogleWorkspaceMigrateManager
{
    return new GoogleApiGoogleWorkspaceMigrateManager();
}
