<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleWorkspaceAdminManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_workspace_admin");
    }
}

function google_google_workspace_admin_core_manager(): GoogleCoreGoogleWorkspaceAdminManager
{
    return new GoogleCoreGoogleWorkspaceAdminManager();
}
