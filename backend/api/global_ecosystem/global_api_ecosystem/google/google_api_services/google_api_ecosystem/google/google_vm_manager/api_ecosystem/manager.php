<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/api_runtime.php';

final class GoogleApiGoogleVmManagerCoreEcosystemManager extends \SupremeSetuHub\Google\Api\GoogleAPIOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_vm_manager");
    }
}

function google_google_vm_manager_api_manager(): GoogleApiGoogleVmManagerCoreEcosystemManager
{
    return new GoogleApiGoogleVmManagerCoreEcosystemManager();
}
