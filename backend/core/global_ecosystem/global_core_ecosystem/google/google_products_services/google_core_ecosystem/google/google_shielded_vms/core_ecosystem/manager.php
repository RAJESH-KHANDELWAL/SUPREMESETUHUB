<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleShieldedVmsCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_shielded_vms");
    }
}

function google_google_shielded_vms_core_manager(): GoogleCoreGoogleShieldedVmsCoreEcosystemManager
{
    return new GoogleCoreGoogleShieldedVmsCoreEcosystemManager();
}
