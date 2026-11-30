<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleSitesManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_sites");
    }
}

function google_google_sites_core_manager(): GoogleCoreGoogleSitesManager
{
    return new GoogleCoreGoogleSitesManager();
}
