<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleAdmobManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_admob");
    }
}

function google_google_admob_core_manager(): GoogleCoreGoogleAdmobManager
{
    return new GoogleCoreGoogleAdmobManager();
}
