<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleVmManagerCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_vm_manager");
    }
}

function google_google_vm_manager_core_manager(): GoogleCoreGoogleVmManagerCoreEcosystemManager
{
    return new GoogleCoreGoogleVmManagerCoreEcosystemManager();
}
