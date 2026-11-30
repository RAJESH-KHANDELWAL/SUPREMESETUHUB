<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleCloudAssetInventoryCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_asset_inventory");
    }
}

function google_google_cloud_asset_inventory_core_manager(): GoogleCoreGoogleCloudAssetInventoryCoreEcosystemManager
{
    return new GoogleCoreGoogleCloudAssetInventoryCoreEcosystemManager();
}
