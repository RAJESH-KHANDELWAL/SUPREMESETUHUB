<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleCloudKmsManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_kms");
    }
}

function google_google_cloud_kms_core_manager(): GoogleCoreGoogleCloudKmsManager
{
    return new GoogleCoreGoogleCloudKmsManager();
}
