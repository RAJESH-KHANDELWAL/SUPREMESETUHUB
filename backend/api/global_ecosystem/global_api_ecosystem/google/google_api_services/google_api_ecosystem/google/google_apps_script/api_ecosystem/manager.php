<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleAppsScriptManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_apps_script");
    }
}

function google_google_apps_script_api_manager(): GoogleApiGoogleAppsScriptManager
{
    return new GoogleApiGoogleAppsScriptManager();
}
