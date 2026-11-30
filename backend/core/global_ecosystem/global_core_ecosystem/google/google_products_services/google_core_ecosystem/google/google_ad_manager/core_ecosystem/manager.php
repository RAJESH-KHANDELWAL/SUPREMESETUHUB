<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleAdManagerManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_ad_manager");
    }
}

function google_google_ad_manager_core_manager(): GoogleCoreGoogleAdManagerManager
{
    return new GoogleCoreGoogleAdManagerManager();
}
