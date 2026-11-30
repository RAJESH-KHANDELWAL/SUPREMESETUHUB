<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleVmwareEngineCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_vmware_engine");
    }
}

function google_google_vmware_engine_core_manager(): GoogleCoreGoogleVmwareEngineCoreEcosystemManager
{
    return new GoogleCoreGoogleVmwareEngineCoreEcosystemManager();
}
