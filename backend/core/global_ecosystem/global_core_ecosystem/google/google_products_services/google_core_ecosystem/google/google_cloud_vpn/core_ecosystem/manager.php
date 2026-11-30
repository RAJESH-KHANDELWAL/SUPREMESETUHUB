<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleCloudVpnCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_vpn");
    }
}

function google_google_cloud_vpn_core_manager(): GoogleCoreGoogleCloudVpnCoreEcosystemManager
{
    return new GoogleCoreGoogleCloudVpnCoreEcosystemManager();
}
