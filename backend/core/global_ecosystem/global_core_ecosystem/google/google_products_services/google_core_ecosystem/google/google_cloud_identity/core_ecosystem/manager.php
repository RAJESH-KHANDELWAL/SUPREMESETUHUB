<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleCloudIdentityManager extends \\SupremeSetuHub\\Google\\Core\\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_identity");
    }
}

function google_google_cloud_identity_core_manager(): GoogleCoreGoogleCloudIdentityManager
{
    return new GoogleCoreGoogleCloudIdentityManager();
}
