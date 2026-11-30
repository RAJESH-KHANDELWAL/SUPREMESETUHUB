<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleCloudNgfwCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_ngfw");
    }
}

function google_google_cloud_ngfw_core_manager(): GoogleCoreGoogleCloudNgfwCoreEcosystemManager
{
    return new GoogleCoreGoogleCloudNgfwCoreEcosystemManager();
}
