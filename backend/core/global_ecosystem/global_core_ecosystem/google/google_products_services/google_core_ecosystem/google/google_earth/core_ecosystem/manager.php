<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleEarthManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_earth");
    }
}

function google_google_earth_core_manager(): GoogleCoreGoogleEarthManager
{
    return new GoogleCoreGoogleEarthManager();
}
