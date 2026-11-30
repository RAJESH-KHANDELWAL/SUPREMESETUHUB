<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleCloudMarketplaceCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_marketplace");
    }
}

function google_google_cloud_marketplace_core_manager(): GoogleCoreGoogleCloudMarketplaceCoreEcosystemManager
{
    return new GoogleCoreGoogleCloudMarketplaceCoreEcosystemManager();
}
