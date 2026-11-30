<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleCloudAssetInventoryCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_asset_inventory");
    }
}

function google_google_cloud_asset_inventory_api_manager(): GoogleApiGoogleCloudAssetInventoryCoreEcosystemManager
{
    return new GoogleApiGoogleCloudAssetInventoryCoreEcosystemManager();
}
