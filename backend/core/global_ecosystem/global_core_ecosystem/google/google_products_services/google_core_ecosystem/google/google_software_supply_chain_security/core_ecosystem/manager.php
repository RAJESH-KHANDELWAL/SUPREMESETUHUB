<?php
declare(strict_types=1);

require_once dirname(__DIR__, 2) . '/core_runtime.php';

final class GoogleCoreGoogleSoftwareSupplyChainSecurityCoreEcosystemManager extends \SupremeSetuHub\Google\Core\GoogleCoreOfferingManager
{
    public function __construct()
    {
        parent::__construct("google_software_supply_chain_security");
    }
}

function google_google_software_supply_chain_security_core_manager(): GoogleCoreGoogleSoftwareSupplyChainSecurityCoreEcosystemManager
{
    return new GoogleCoreGoogleSoftwareSupplyChainSecurityCoreEcosystemManager();
}
