<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleWorkspaceMarketplaceManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_workspace_marketplace");
    }
}

function google_google_workspace_marketplace_core_manager(): GoogleCoreGoogleWorkspaceMarketplaceManager
{
    return new GoogleCoreGoogleWorkspaceMarketplaceManager();
}
