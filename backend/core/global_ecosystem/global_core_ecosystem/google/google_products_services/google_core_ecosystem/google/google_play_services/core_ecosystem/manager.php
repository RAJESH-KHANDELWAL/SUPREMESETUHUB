<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGooglePlayServicesManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_play_services");
    }
}

function google_google_play_services_core_manager(): GoogleCoreGooglePlayServicesManager
{
    return new GoogleCoreGooglePlayServicesManager();
}
