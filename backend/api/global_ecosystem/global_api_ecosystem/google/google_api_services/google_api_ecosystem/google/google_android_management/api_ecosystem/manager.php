<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleAndroidManagementManager extends \\SupremeSetuHub\\Google\\Api\\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_android_management");
    }
}

function google_google_android_management_api_manager(): GoogleApiGoogleAndroidManagementManager
{
    return new GoogleApiGoogleAndroidManagementManager();
}
