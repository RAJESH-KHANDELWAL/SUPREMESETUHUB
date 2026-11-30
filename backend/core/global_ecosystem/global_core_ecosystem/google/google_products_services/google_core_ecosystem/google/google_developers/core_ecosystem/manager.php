<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleDevelopersManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_developers");
    }
}

function google_google_developers_core_manager(): GoogleCoreGoogleDevelopersManager
{
    return new GoogleCoreGoogleDevelopersManager();
}
