<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleWorkspaceMarketplaceManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_workspace_marketplace");
    }
}

function google_google_workspace_marketplace_api_manager(): GoogleApiGoogleWorkspaceMarketplaceManager
{
    return new GoogleApiGoogleWorkspaceMarketplaceManager();
}
