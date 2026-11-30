<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleCloudIamManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_iam");
    }
}

function google_google_cloud_iam_core_manager(): GoogleCoreGoogleCloudIamManager
{
    return new GoogleCoreGoogleCloudIamManager();
}
