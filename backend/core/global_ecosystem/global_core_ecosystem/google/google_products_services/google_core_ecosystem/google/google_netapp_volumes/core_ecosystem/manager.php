<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleNetappVolumesCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_netapp_volumes");
    }
}

function google_google_netapp_volumes_core_manager(): GoogleCoreGoogleNetappVolumesCoreEcosystemManager
{
    return new GoogleCoreGoogleNetappVolumesCoreEcosystemManager();
}
