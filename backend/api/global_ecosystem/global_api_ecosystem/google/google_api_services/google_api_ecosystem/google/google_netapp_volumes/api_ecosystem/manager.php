<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleNetappVolumesCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_netapp_volumes");
    }
}

function google_google_netapp_volumes_api_manager(): GoogleApiGoogleNetappVolumesCoreEcosystemManager
{
    return new GoogleApiGoogleNetappVolumesCoreEcosystemManager();
}
