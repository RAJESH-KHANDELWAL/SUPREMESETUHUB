<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleShieldedVmsCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_shielded_vms");
    }
}

function google_google_shielded_vms_api_manager(): GoogleApiGoogleShieldedVmsCoreEcosystemManager
{
    return new GoogleApiGoogleShieldedVmsCoreEcosystemManager();
}
