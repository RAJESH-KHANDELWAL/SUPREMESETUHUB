<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleVmwareEngineCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_vmware_engine");
    }
}

function google_google_vmware_engine_api_manager(): GoogleApiGoogleVmwareEngineCoreEcosystemManager
{
    return new GoogleApiGoogleVmwareEngineCoreEcosystemManager();
}
