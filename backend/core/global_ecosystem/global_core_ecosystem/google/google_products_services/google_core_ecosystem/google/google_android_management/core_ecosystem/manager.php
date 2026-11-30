<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleAndroidManagementManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_android_management");
    }
}

function google_google_android_management_core_manager(): GoogleCoreGoogleAndroidManagementManager
{
    return new GoogleCoreGoogleAndroidManagementManager();
}
