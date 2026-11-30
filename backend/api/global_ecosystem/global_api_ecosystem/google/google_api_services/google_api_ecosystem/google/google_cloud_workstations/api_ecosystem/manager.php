<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleCloudWorkstationsCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_cloud_workstations");
    }
}

function google_google_cloud_workstations_api_manager(): GoogleApiGoogleCloudWorkstationsCoreEcosystemManager
{
    return new GoogleApiGoogleCloudWorkstationsCoreEcosystemManager();
}
