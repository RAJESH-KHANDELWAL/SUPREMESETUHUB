<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleAppsScriptManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_apps_script");
    }
}

function google_google_apps_script_core_manager(): GoogleCoreGoogleAppsScriptManager
{
    return new GoogleCoreGoogleAppsScriptManager();
}
