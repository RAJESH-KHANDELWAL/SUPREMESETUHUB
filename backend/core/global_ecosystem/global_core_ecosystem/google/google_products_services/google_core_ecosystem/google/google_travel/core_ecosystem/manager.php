<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleTravelManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_travel");
    }
}

function google_google_travel_core_manager(): GoogleCoreGoogleTravelManager
{
    return new GoogleCoreGoogleTravelManager();
}
