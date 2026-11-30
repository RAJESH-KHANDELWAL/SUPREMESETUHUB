<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleRoutesManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_routes");
    }
}

function google_google_routes_core_manager(): GoogleCoreGoogleRoutesManager
{
    return new GoogleCoreGoogleRoutesManager();
}
